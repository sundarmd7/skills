# Per-branch approval protocol

The agent MUST run this protocol between Phase 1 (Discover) and Phase 3
(Crawl). No HTTP request beyond the initial `firecrawl map` may be issued
until the protocol completes.

## Invocation

Use the `AskQuestion` tool, one question per immediate child branch of the
seed. Group multiple branches into a single `AskQuestion` call only when
they fit within the tool's question-count limit — otherwise split.

### Standard option set

For every branch, present three options:

| id     | label                                                          | effect on subtree                                      |
| ------ | -------------------------------------------------------------- | ------------------------------------------------------ |
| `yes`  | Yes — crawl this branch and everything under it                | include entire subtree                                 |
| `no`   | No — skip this branch entirely                                 | prune entire subtree                                   |
| `ask`  | Yes, but ask again for each of its children                    | include only the branch root, recurse to grandchildren |

If a branch has zero children below it, omit the `ask` option (it would be
identical to `yes`).

### Question phrasing

Always include the **full path** of the branch and the **discovered page
count** in the prompt. Example:

> Branch `/de/Service-Verwaltung/Kfz-Zulassung/Dienstleistungen` (47 pages)
>
> This subtree contains: Abmeldung, Wunschkennzeichen, Kennzeichen
> beantragen (12 variants), Ummeldung (4 variants), Ersatzfahrzeugbrief, …
>
> Crawl this whole subtree?

Showing the **first ~5 child labels** in the prompt helps the user make an
informed decision without expanding the tree.

## Recursion rule

When the user picks `ask` on branch `B`:

1. Persist `B` itself to the approved set immediately.
2. Enumerate `B.children` from `tree.json`.
3. Ask the same standard option set for each direct child of `B`.
4. Continue recursively until every reachable node has been explicitly
   accepted, rejected, or recursed into.

There is no implicit "skip" for unanswered branches. Every in-scope node
under the seed must have a recorded decision before Phase 3.

## Final confirmation

After the tree has been fully resolved, summarise:

> Approved: 73 pages across 4 branches.
> Rejected: 19 pages across 2 branches.
>
> Proceed to crawl 73 pages?

Use a final two-option `AskQuestion`:

| id        | label                                                            |
| --------- | ---------------------------------------------------------------- |
| `crawl`   | Yes — start the crawl now                                        |
| `revise`  | No — let me revise some Y/N decisions before crawling            |

If `revise`, re-open `decisions.json` and re-ask only the branches the user
flags. Do not silently re-ask everything.

## Persistence

Every answer is appended to `.firecrawl/voice-rag/<slug>/decisions.json`:

```json
{
  "seed": "https://www.example.org/de/Service-Verwaltung/Kfz-Zulassung",
  "captured_at": "2026-05-12T08:30:00Z",
  "decisions": [
    { "path": "/de/Service-Verwaltung/Kfz-Zulassung/Dienstleistungen", "answer": "ask"  },
    { "path": "/de/Service-Verwaltung/Kfz-Zulassung/Dienstleistungen/Kennzeichen", "answer": "yes" },
    { "path": "/de/Service-Verwaltung/Kfz-Zulassung/Standorte", "answer": "no" }
  ],
  "approved_count": 73,
  "rejected_count": 19
}
```

On re-run, `build_tree.py` reads this file and replays the decisions. New
branches that didn't exist on the previous run still get a fresh question.

## Anti-patterns

These are explicit failures of the protocol — do not do them:

- ❌ Crawling a branch the user marked `no`.
- ❌ Skipping the final confirmation because "the user already said yes to
  each branch".
- ❌ Asking a single combined question like "approve everything?" instead of
  per-branch Y/N.
- ❌ Letting the user answer freely-typed text in place of the structured
  `AskQuestion` options.
- ❌ Treating the seed URL itself as needing approval — it's the input, by
  definition included.
