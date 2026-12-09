# Hierarchy containment rules

The single most important guarantee this skill makes: **the crawl never
leaves the subtree rooted at the seed URL.**

This document specifies, exactly, what "subtree" means.

## Canonical form

Before any comparison, every URL — seed and candidate — is reduced to a
canonical 3-tuple `(scheme, host, path_segments)`:

| Component       | Rule                                                                       |
| --------------- | -------------------------------------------------------------------------- |
| `scheme`        | Force `https`. A candidate that uses `http` is upgraded for comparison.    |
| `host`          | Lower-cased. Leading `www.` stripped on both sides.                        |
| `path_segments` | URL-decoded, split on `/`, leading/trailing empties dropped. Case kept.    |
| query           | Stripped before comparison; kept on the cleaned URL only if `--keep-query` |
| fragment        | Always stripped                                                            |

A trailing slash on the seed has no effect: `/Kfz-Zulassung` and
`/Kfz-Zulassung/` resolve to the same `path_segments` list.

## In-scope predicate

A candidate URL `C` is **in scope** iff ALL of the following are true:

1. `C.scheme == "https"` (after the http→https upgrade above)
2. `C.host == seed.host` (after lower-case + www-strip)
3. `len(C.path_segments) >= len(seed.path_segments)`
4. For all `i` in `[0, len(seed.path_segments))`:
   `C.path_segments[i] == seed.path_segments[i]`

Equivalently: `C`'s path, treated as a `/`-delimited segment list, must
start with the seed's segment list as a prefix.

## Out-of-scope categories (recorded in `rejected.txt`)

Every dropped URL is tagged with one of these reasons:

| Tag                  | Meaning                                                             |
| -------------------- | ------------------------------------------------------------------- |
| `non-http`           | Scheme isn't http/https (`mailto:`, `tel:`, `javascript:`, …)       |
| `different-host`     | Different host after canonicalisation                               |
| `different-subdomain`| Same registrable domain but different subdomain                     |
| `upstream`           | Path is a strict prefix of seed (e.g. seed parent or grandparent)   |
| `sibling`            | Shares prefix up to `seed.depth - 1` but diverges at the last seg   |
| `cross-branch`       | Diverges from seed somewhere above the seed's leaf segment          |
| `fragment-only`      | Same URL as seed but with `#...` only                               |
| `query-variant`      | Same canonical URL as a previously-accepted page (e.g. `?print=1`)  |

If the seed is `https://www.example.org/de/Service-Verwaltung/Kfz-Zulassung`:

| Candidate                                                                  | Verdict                | Tag                  |
| -------------------------------------------------------------------------- | ---------------------- | -------------------- |
| `https://www.example.org/de/Service-Verwaltung/Kfz-Zulassung`              | in scope (seed itself) | —                    |
| `https://www.example.org/de/Service-Verwaltung/Kfz-Zulassung/Lörrach`     | in scope               | —                    |
| `https://example.org/de/Service-Verwaltung/Kfz-Zulassung/Online`           | in scope (www stripped)| —                    |
| `http://www.example.org/de/Service-Verwaltung/Kfz-Zulassung/Online`        | in scope (http→https)  | —                    |
| `https://www.example.org/de/Service-Verwaltung/`                           | rejected               | `upstream`           |
| `https://www.example.org/de/Service-Verwaltung/Fachbereiche`               | rejected               | `sibling`            |
| `https://www.example.org/de/Politik/`                                      | rejected               | `cross-branch`       |
| `https://service.example.org/...`                                          | rejected               | `different-subdomain`|
| `https://other.org/de/...`                                                 | rejected               | `different-host`     |
| `mailto:foo@example.org`                                                   | rejected               | `non-http`           |
| `https://www.example.org/de/Service-Verwaltung/Kfz-Zulassung#section`      | rejected               | `fragment-only`      |
| `https://www.example.org/de/Service-Verwaltung/Kfz-Zulassung?print=true`   | rejected if seed already accepted | `query-variant` |

## Subdomain override

If the user explicitly asks to include a subdomain (common when a service
page embeds an iframe-backed widget on a separate `service.*` host), accept
that subdomain only — never the whole sibling-subdomain space. The
override is recorded in `decisions.json` so re-runs replay it.

## Trailing-segment matching gotcha

A common bug is treating string-prefix as path-prefix. The correct check is
on **segments**, not on the raw path string. Without segment-aware matching:

- Seed `/foo` would wrongly accept `/foo-bar/baz`.
- Seed `/foo/bar` would wrongly accept `/foo/barbaz`.

`build_tree.py` is segment-aware by construction. Hand-written URL filters
in any other helper script MUST match it segment-for-segment or they'll
silently leak siblings into the crawl.
