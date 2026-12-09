#!/usr/bin/env python3
"""Stable, filesystem-safe slug for a given URL.

Used by the voice-rag-crawler skill to name scraped page files. The slug is
deterministic so re-runs overwrite the same file rather than creating a
parallel one.
"""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
import urllib.parse


def slugify(url: str, keep_query_keys: tuple[str, ...] = ()) -> str:
    parsed = urllib.parse.urlsplit(url)
    path = urllib.parse.unquote(parsed.path or "")
    segments = [seg for seg in path.split("/") if seg]
    joined = "__".join(segments) if segments else (parsed.netloc.lower() or "index")
    if keep_query_keys and parsed.query:
        kept = sorted(
            (k.lower(), v)
            for k, v in urllib.parse.parse_qsl(parsed.query, keep_blank_values=True)
            if k.lower() in keep_query_keys
        )
        if kept:
            qpart = "__".join(f"{k}-{v}" for k, v in kept)
            joined = f"{joined}__{qpart}"
    normalized = unicodedata.normalize("NFKD", joined)
    ascii_form = normalized.encode("ascii", "ignore").decode("ascii")
    safe = re.sub(r"[^A-Za-z0-9._-]+", "-", ascii_form).strip("-._").lower()
    if not safe:
        safe = "index"
    return safe[:200]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument(
        "--keep-query-keys",
        default="",
        help=(
            "Comma-separated lowercase query parameter names whose values "
            "participate in the slug identity. Use for CMS sites where query "
            'values denote distinct pages (e.g. "id,item,view").'
        ),
    )
    args = ap.parse_args()
    if not args.url:
        print("missing URL", file=sys.stderr)
        return 2
    keep_query_keys = tuple(
        k.strip().lower() for k in args.keep_query_keys.split(",") if k.strip()
    )
    print(slugify(args.url, keep_query_keys=keep_query_keys))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
