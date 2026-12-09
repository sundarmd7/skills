# ~/.skills — Universal Skills Directory

Single source of truth for all AI coding agent skills. Each tool reads from here via symlinks or generated index files.

## Structure

```
~/.skills/
├── compound-engineering-skills/   # 42 skills from EveryInc
├── compound-engineering-agents/   # 25+ review/research/design agents
├── sundars-skills/                # Personal custom skills
├── link.sh                        # Run to wire up all tools
└── README.md
```

## Supported Tools

| Tool | Method | Auto? |
|------|--------|-------|
| Claude Code | Symlinks from `~/.claude/plugins/local/` | Yes |
| Codex CLI | Generated `~/.codex/AGENTS.md` with imports | Yes |
| Gemini CLI | `@import` directives in `~/.gemini/GEMINI.md` | Yes |
| Kiro | Symlinks in `~/.kiro/skills/` | Yes |
| Copilot (VS Code) | Symlinks in `~/Library/.../prompts/` | Yes |
| Windsurf | Note in `global_rules.md` (6K char limit) | Partial |
| Cursor | No global file path (UI only) | Manual |

## Usage

After adding or removing skills, re-run:

```bash
~/.skills/link.sh
```

## Adding a new skill

1. Create a folder under `sundars-skills/` (or a new top-level collection)
2. Add a `SKILL.md` inside it
3. Run `~/.skills/link.sh` to propagate to all tools
