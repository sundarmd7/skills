---
name: bust-files-scriptwriter
description: Generate razor-sharp, high-comedy Bust Files scripts via the v5.4 Dual-Track Research Lock + Single-Narrator Writers' Room pipeline (Gate 00B Research Lock -> Pass 1/03A Joke-Free Documentary Spine from chXX_facts.json -> Stage 03B Editorial/45s Attention & Visual-Breathing Slot Pass -> Pass 2/03C qwen4-obliterated Multi-Platform Crowd-Comedy Punch-Up from chXX_comedy.json + gemma3:27b External Pairwise Judge + Legal Guardrails -> Pass 3 Table Read & strict Gate 03 Lint). Zero .env or paid API keys required — runs via local Ollama or Colab GPU. Use BEFORE voice generation, storyboarding, or pattern-interrupt placement.
---

# Bust Files Scriptwriter (v5.4) — Dual-Track Research Lock, Single-Narrator 45s Cadence & External Pairwise Tournament

Great visuals and sound **cannot save flat exposition, unverified claims, or predictable AI-slop jokes**. Bust Files v5.4 runs a **strictly isolated, single-narrator, Dual-Track Research-Locked Writers' Room** driven by `departments/03_writers_room/run.py` and `departments/03_writers_room/generate_episode.py`.

---

## Non-Negotiable Pre-Condition: Dual-Track Research Lock (`gate_00b_research_depth.py`)

**Scriptwriting (`02_showrunner` / `03_writers_room`) MUST NOT BEGIN** until BOTH research tracks are compiled and SHA-256 locked (`episodes/<slug>/handoffs/00b_research_lock.json`):
- **Track 1 (100% Joke-Free Forensic Facts):** `research_swarm/evidence_ledger.json`, joke-free `fact_bible.md`, `sources.md`, and `< 1,200`-token `research_swarm/chapter_packets/chXX_facts.json` (facts `F*`, primary sources `S*`, OCR quotes `Q*`, Headfake pairs `H*`, mechanism chain, micro-scenes `M*`, `legal_guardrails[].do_not_say`).
- **Track 2 (Multi-Platform Crowd-Validated Comedy):** `research_swarm/comedy_dossier.json` and `chXX_comedy.json` (`>= 3–4` platforms, `>= 50%` comment gold from YouTube/Reddit/IG/TikTok/HN + viral tweets, `<= 2` per thread, optional pre-parsed `setup_premise` → `punchline` + `tag`, `delivery_mode="verbatim_weave" | "tight_remix" | "angle_synthesis"`).

```bash
# Verify Dual-Track Research Lock before scripting:
python3 /Users/sundardas/github/bust-files/gates/gate_00b_research_depth.py \
  episodes/<slug>/handoffs/00b_research_lock.json --strict
```

---

## Canonical Voice & Model Configuration (v5.4)

- **100% Single Locked Adult `NARRATOR`** (`max_cameos_per_chapter = 0`, ZERO `CAMEO_EXEC`/`CAMEO_SKEPTIC` speaker switches). Quote/steel-man corporate claims cleanly inside attributed third-person narrator prose (`"Holmes promised..."`), pairing `12–26w` factual setups with crisp `4–10w` deadpan kill-shots.
- **Pitcher / Comedy Engine:** `qwen4-obliterated` (`thinking=OFF`, `< 3,500` tokens per stateless call).
- **External Cross-Family Judge & Narrative/Editorial Model:** `gemma3:27b` (`thinking=OFF`, zero self-judging).
- **Zero `.env` / Paid API Keys:** Runs on local Ollama (`http://127.0.0.1:11434/v1`) or Colab GPU via `scripts/colab_llm_server.sh`. Never use 2B–3B toy models.

```bash
# Canonical Department 03 entrypoint (consumes 02_beat_sheet.json + chXX_facts.json + chXX_comedy.json):
python3 /Users/sundardas/github/bust-files/departments/03_writers_room/run.py \
  --episode-dir episodes/<slug> \
  --base-url http://127.0.0.1:11434/v1 \
  --pitch-models qwen4-obliterated \
  --judge-model gemma3:27b
```

**Outputs written to `episodes/<slug>/`:**
- `script_final.md` — Locked single-narrator script with `[SETUP]`/`[SKETCH]`/`[/SKETCH]` blocks and strict lint compliance.
- `dialogue_tts.json` — Linted `Qwen3-TTS` JSON for `vault/locked_narrator_anchor_v3_forensic_us.wav`.
- `handoffs/03_writers_room.json` — Handoff carrying `attention_45s_audit`, `visual_slots_by_beat`, `legal_guardrails_enforced`, and verbatim `hook_contract`.
- `logs/03_writers_room/{run_trace.json,report.md}` — Private audit trail (forbidden to downstream departments).

---

## The 3-Pass + Table-Read Chapter-Chunked Architecture (`generate_episode.py`)

| Stage | Module / Function | Thinking / Temp | What Happens |
|---|---|---|---|
| **Pass 1 (Stage 03A): Joke-Free Documentary Spine** | `run_pass1_narrative_spine` (`gemma3:27b`) | `OFF` · `0.35` | Consumes Track 1 **`chXX_facts.json`** directly (`Q*`, `H*`, `M*`, `legal_guardrails`, `< 3,500` tokens). Zero jokes. Drives every chapter through the **4-Step Dopamine Loop** (Stakes → Big Question → Headfake → Rehook) and runs deterministic fact + `legal_guardrails[].do_not_say` verification immediately. |
| **Stage 03B: Editorial, 45s Attention & Visual-Breathing Pass** | `run_stage03b_editorial_timing_pass` + `audit_and_plan_45s_attention` | `OFF` · `0.25` | Walks the draft at `155 WPM`, flags any flat stretch `> 45s`, cuts filler between factual setup (`12–26w`) and deadpan snap (`4–10w`), carves explicit visual-breathing slot markers (`[VISUAL: doc_ocr Q*]`, `[LATERAL_VISUAL: ...]`, `[MOVIE_CB: ...]`), and fails closed on any fact/legal regression. |
| **Pass 2 (Stage 03C): Multi-Platform Comedy Punch-Up + External Judge** | `run_pass2_targeted_punchup` (`qwen4-obliterated` + `gemma3:27b`) + `judge_tournament.py` | `OFF` · `0.90` / `0.20` | Consumes **`chXX_comedy.json`** (`setup_premise` → `punchline` + `tag`, `verbatim_weave` allowed when tightly set up) + Mechanism-RAG skeletons (`retrieve_jokes.py`). Judged externally by `gemma3:27b`: (1) **Predictability Kill-Switch** (protects tightly set up `verbatim_weave` crowd gold), (2) **Fact, Legal (`do_not_say`) & Taste Gate**, (3) **Round-Robin Pairwise Voting** scoring **timing tightness**, **setup-to-payoff cohesion**, and filmable imagery (Bradley-Terry ranking, zero `/100` rubrics), (4) DPO logging to `vault/dpo_pairs.jsonl`. |
| **Pass 3 + Stage 5: Table Read, Mechanical Compile & Strict Gate 03** | `run_pass3_table_read` + `run_stage5_mechanical_pass` + `gates/gate_03_comedy_lint.py` | `OFF` · `0.25` | Preserves winning Pass 2 beats verbatim, enforces Rolling Continuity Ledger across chapters, compiles `script_final.md` + `dialogue_tts.json`, and enforces `--strict` lint including `fact_checker.py` (`legal_guardrails[].do_not_say`). |

---

## Non-Negotiable Quality & Safety Invariants

1. **Literal `< 3,500`-Token Crash Guard & Stateless Calls:** Every creative LLM call asserts `estimate_tokens(messages) < 3500` and `thinking_tokens == 0`. Never stuff giant banlists or full un-sliced research dumps into prompts — always consume pre-sliced `chXX_facts.json` and `chXX_comedy.json`.
2. **Track 1 / Track 2 Separation Wall:** `01_packaging` and `02_showrunner` NEVER read `comedy_dossier.json` or `chXX_comedy.json`. Only `03_writers_room` Stage 03C (and downstream visual/audio binding in `05`/`06`) consumes Track 2 comedy hooks.
3. **Zero Stacked Jokes & 45s Re-Engagement:** Land at most ONE crisp punchline per targeted beat (`12–26w` setup → `4–10w` deadpan snap), leave explicit breathing room for lateral visuals (`wp_*`/`sim_*`) and movie/TV callbacks (`movie_*`), and guarantee a re-engagement spike every `<= 45s`.
4. **Hard Legal Guardrails (`legal_guardrails[].do_not_say`):** `fact_checker.py`, `judge_tournament.py`, and `gates/gate_03_comedy_lint.py` reject any turn that matches a forbidden libel phrase or calls an `"alleged"`/`"charged"` entity convicted/guilty.
5. **Log Human Picks to DPO:** Whenever you prefer an alt or hand-rewrite a beat, log it via `python3 scripts/log_human_pick.py --trace <run_trace.json> --beat <beat_id> --chosen "..."`.
