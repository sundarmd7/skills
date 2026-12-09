#!/usr/bin/env python3
"""Build the in-scope crawl tree from a firecrawl-map output.

Reads:
  - --seed: the seed URL
  - --map:  JSON produced by `firecrawl map <seed-url> --json`

Writes:
  - --out (tree.json):     full in-scope tree, structured
  - <out-dir>/tree.txt:    human-readable rendering for chat display
  - <out-dir>/rejected.txt: every dropped URL, with a reason tag

The hierarchy rules implemented here MUST match
rules/hierarchy.md exactly. If you change one, change the other.
"""

from __future__ import annotations

import argparse
import json
import sys
import urllib.parse
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Canonical:
    scheme: str
    host: str
    segments: tuple[str, ...]
    query_signature: tuple[tuple[str, str], ...] = ()


def canonicalize(url: str, keep_query_keys: tuple[str, ...] = ()) -> Canonical | None:
    """Return canonical form, or None for non-http(s) URLs.

    keep_query_keys: lowercase query parameter names whose values participate
    in the canonical identity (e.g. ("id", "item", "view") for CMS sites where
    distinct query values denote distinct pages, not print variants).
    """
    try:
        parsed = urllib.parse.urlsplit(url)
    except ValueError:
        return None
    scheme = parsed.scheme.lower()
    if scheme not in ("http", "https"):
        return None
    host = parsed.hostname or ""
    host = host.lower()
    if host.startswith("www."):
        host = host[4:]
    path = urllib.parse.unquote(parsed.path or "")
    segments = tuple(seg for seg in path.split("/") if seg)
    query_signature: tuple[tuple[str, str], ...] = ()
    if keep_query_keys and parsed.query:
        kept = []
        for key, value in urllib.parse.parse_qsl(parsed.query, keep_blank_values=True):
            if key.lower() in keep_query_keys:
                kept.append((key.lower(), value))
        kept.sort()
        query_signature = tuple(kept)
    return Canonical(scheme="https", host=host, segments=segments, query_signature=query_signature)


def classify(
    seed: Canonical,
    candidate_url: str,
    seed_url: str,
    keep_query_keys: tuple[str, ...] = (),
) -> tuple[str, str]:
    """Return (verdict, reason). verdict in {'in-scope', 'reject'}."""
    parsed = urllib.parse.urlsplit(candidate_url)
    if parsed.scheme.lower() not in ("http", "https"):
        return "reject", "non-http"
    cand = canonicalize(candidate_url, keep_query_keys=keep_query_keys)
    if cand is None:
        return "reject", "non-http"

    # Fragment-only against the seed itself.
    seed_clean = urllib.parse.urlsplit(seed_url)
    if (
        cand.host == seed.host
        and cand.segments == seed.segments
        and parsed.fragment
        and not parsed.query
    ):
        return "reject", "fragment-only"

    if cand.host != seed.host:
        # Same registrable domain check: if last 2 labels match, it's a subdomain.
        seed_labels = seed.host.split(".")
        cand_labels = cand.host.split(".")
        if len(seed_labels) >= 2 and len(cand_labels) >= 2 and seed_labels[-2:] == cand_labels[-2:]:
            return "reject", "different-subdomain"
        return "reject", "different-host"

    if len(cand.segments) < len(seed.segments):
        return "reject", "upstream"

    for i, seg in enumerate(seed.segments):
        if cand.segments[i] != seg:
            # Diverged before reaching the seed's leaf.
            if i == len(seed.segments) - 1:
                return "reject", "sibling"
            return "reject", "cross-branch"

    return "in-scope", ""


def extract_urls(map_json: dict) -> list[str]:
    """firecrawl map output formats vary by version. Handle the common shapes."""
    out: list[str] = []
    # Shape 1: {"data": {"links": [{"url": "..."}]}}
    data = map_json.get("data") if isinstance(map_json, dict) else None
    if isinstance(data, dict):
        for link in data.get("links", []) or []:
            if isinstance(link, dict) and link.get("url"):
                out.append(link["url"])
            elif isinstance(link, str):
                out.append(link)
        for url in data.get("urls", []) or []:
            if isinstance(url, str):
                out.append(url)
    # Shape 2: {"urls": ["..."]}
    if isinstance(map_json, dict):
        for url in map_json.get("urls", []) or []:
            if isinstance(url, str):
                out.append(url)
    # Shape 3: ["..."]
    if isinstance(map_json, list):
        for entry in map_json:
            if isinstance(entry, str):
                out.append(entry)
            elif isinstance(entry, dict) and entry.get("url"):
                out.append(entry["url"])
    seen = set()
    unique: list[str] = []
    for url in out:
        if url not in seen:
            seen.add(url)
            unique.append(url)
    return unique


@dataclass
class Node:
    path: str  # full path including seed prefix, no trailing slash
    label: str  # last segment
    urls: list[str] = field(default_factory=list)  # canonical URLs at this node
    children: dict[str, "Node"] = field(default_factory=dict)

    def page_count(self) -> int:
        return len(self.urls) + sum(child.page_count() for child in self.children.values())


def build_tree(seed: Canonical, urls: list[str], keep_query_keys: tuple[str, ...] = ()) -> Node:
    root_path = "/" + "/".join(seed.segments) if seed.segments else "/"
    root_label = seed.segments[-1] if seed.segments else seed.host
    root = Node(path=root_path, label=root_label)
    for url in urls:
        cand = canonicalize(url, keep_query_keys=keep_query_keys)
        if cand is None:
            continue
        rel = cand.segments[len(seed.segments):]
        node = root
        running_path = root_path
        if not rel:
            node.urls.append(_normalize(url, keep_query_keys=keep_query_keys))
            continue
        for segment in rel:
            running_path = (running_path.rstrip("/") + "/" + segment) if running_path != "/" else "/" + segment
            if segment not in node.children:
                node.children[segment] = Node(path=running_path, label=segment)
            node = node.children[segment]
        node.urls.append(_normalize(url, keep_query_keys=keep_query_keys))
    return root


def _normalize(url: str, keep_query_keys: tuple[str, ...] = ()) -> str:
    parsed = urllib.parse.urlsplit(url)
    query_out = ""
    if keep_query_keys and parsed.query:
        kept = [
            (k.lower(), v)
            for k, v in urllib.parse.parse_qsl(parsed.query, keep_blank_values=True)
            if k.lower() in keep_query_keys
        ]
        kept.sort()
        query_out = urllib.parse.urlencode(kept)
    return urllib.parse.urlunsplit(
        ("https", parsed.netloc.lower().removeprefix("www."), parsed.path, query_out, "")
    )


def to_dict(node: Node) -> dict:
    return {
        "path": node.path,
        "label": node.label,
        "page_count": node.page_count(),
        "urls": sorted(set(node.urls)),
        "children": [to_dict(child) for _, child in sorted(node.children.items())],
    }


def render_tree(node: Node, prefix: str = "", is_last: bool = True, is_root: bool = True) -> list[str]:
    lines = []
    if is_root:
        lines.append(f"{node.label}  ({node.page_count()} pages)  [seed]")
    else:
        connector = "└── " if is_last else "├── "
        lines.append(f"{prefix}{connector}{node.label}  ({node.page_count()} pages)")
    items = sorted(node.children.items())
    for idx, (_, child) in enumerate(items):
        child_is_last = idx == len(items) - 1
        if is_root:
            child_prefix = ""
        else:
            child_prefix = prefix + ("    " if is_last else "│   ")
        lines.extend(render_tree(child, child_prefix, child_is_last, is_root=False))
    return lines


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", required=True)
    ap.add_argument("--map", dest="map_path", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument(
        "--keep-query-keys",
        default="",
        help=(
            "Comma-separated lowercase query parameter names whose values "
            "participate in the canonical URL identity. Use this for CMS sites "
            "where distinct query values denote distinct pages "
            '(e.g. "id,item,view"). Default: empty (strip all query).'
        ),
    )
    args = ap.parse_args()

    keep_query_keys: tuple[str, ...] = tuple(
        k.strip().lower() for k in args.keep_query_keys.split(",") if k.strip()
    )

    seed = canonicalize(args.seed, keep_query_keys=keep_query_keys)
    if seed is None:
        print("Seed URL is not http/https", file=sys.stderr)
        return 2

    try:
        map_json = json.loads(args.map_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"Could not parse map JSON: {exc}", file=sys.stderr)
        return 2

    raw_urls = extract_urls(map_json)
    if args.seed not in raw_urls:
        raw_urls.append(args.seed)

    in_scope: list[str] = []
    rejected: dict[str, list[str]] = defaultdict(list)
    seen_canonical: set[tuple[str, str, tuple[str, ...], tuple[tuple[str, str], ...]]] = set()
    for url in raw_urls:
        verdict, reason = classify(seed, url, args.seed, keep_query_keys=keep_query_keys)
        if verdict == "in-scope":
            cand = canonicalize(url, keep_query_keys=keep_query_keys)
            if cand is None:
                continue
            key = (cand.scheme, cand.host, cand.segments, cand.query_signature)
            if key in seen_canonical:
                rejected["query-variant"].append(url)
                continue
            seen_canonical.add(key)
            in_scope.append(url)
        else:
            rejected[reason].append(url)

    tree = build_tree(seed, in_scope, keep_query_keys=keep_query_keys)
    tree_dict = to_dict(tree)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(tree_dict, indent=2, ensure_ascii=False), encoding="utf-8")

    tree_txt_path = args.out.parent / "tree.txt"
    tree_txt_path.write_text("\n".join(render_tree(tree)) + "\n", encoding="utf-8")

    rejected_path = args.out.parent / "rejected.txt"
    lines: list[str] = []
    for tag in sorted(rejected):
        for url in sorted(set(rejected[tag])):
            lines.append(f"{tag}\t{url}")
    rejected_path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")

    print(f"seed: {args.seed}")
    print(f"in-scope unique URLs: {len(in_scope)}")
    print(f"rejected URLs: {sum(len(v) for v in rejected.values())}")
    for tag in sorted(rejected):
        print(f"  {tag}: {len(rejected[tag])}")
    print(f"tree.json: {args.out}")
    print(f"tree.txt:  {tree_txt_path}")
    print(f"rejected:  {rejected_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
