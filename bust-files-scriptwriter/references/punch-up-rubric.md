# Writers' Room Punch-Up & Kill-Pass Rubric (v2.0)

Run every Bust Files Pass-1 draft through an **independent Pass-2 Writers' Room Kill-Pass** (fresh context, cross-family model recommended, Thinking Mode `OFF` or `minimal`) before locking, exporting TTS JSON, or storyboarding.

---

## The Pass-2 30%-Cut Mandate

Pass 1 solves **plot, facts, and UCB mechanics** — which inevitably leaves connective tissue, explanatory tails, and polite setups. Pass 2 is pure surgical comedy editing:

- **Target Cut:** **~30% spoken word reduction** from Pass 1 → Pass 2 (**hard minimum `25%`**, verified by `script_comedy_lint.py --compare`).
- **Zero Fact Loss:** Cutting 30% of words must NEVER drop a core sourced fact, legal qualifier (`"alleged"`/`"charged"`), or Act-1 callback seed. Cut filler, throat-clearing, restatements, and double-endings — keep the meat.
- **Zero New Explanatory Glue:** If cutting a sentence makes a turn feel abrupt, sharpen the `BUT` / `THEREFORE` collision or drop a `[STARE 0.8s]` / `[BLACK_CARD]` — never add a bridging sentence.

---

## Persona 1: The Impatient Viewer (Drop-Off, Breath & Jargon Detector)

Pretend you are a 38-year-old scrolling YouTube after work with your thumb hovering over the back button.

Mark **KILL** on any line that violates these checks:
- **Breath-Limit Overflow:** Any turn `> 15` words (unless explicitly tagged `[BUILD-UP]`, `16–26w`, max 1 per 60s) or `> 2` sentences. Aim for **`<= 12` words** per turn.
- **Spoken Citation / Wall Street Jargon (`JARGON-01..06`):** *"SEC Form 10-K"*, *"line 14"*, *"EBITDA"*, *"operating margin"*, *"cannibalization"*, *"activist investor"*, *"indicted on X counts"*. → Move citations to `sources.md`; translate into kitchen-table / piggy-bank English.
- **Stacked Numbers:** More than **1 big financial number** in a single spoken turn (except a tight `<= 16w` A-vs-B contrast like *"paid fourteen, charged ten"*).
- **AI Throat-Clearing & Filler (`THROAT-01..06`, `ADJ-01..06`):** *"In this video..."*, *"Fast forward to..."*, *"Little did they know..."*, *"Now let's talk about..."*, *"literally"*, *"utterly"*, *"insane"*, *"catastrophic dumpster fire"*.
- **Unmotivated Exposition:** Naming a person, date, or stat *before* the viewer has a reason to care.

---

## Persona 2: The Comedy & Tension Doctor (UCB Same-Game + End-on-Funniest-Word)

Audit every comedic beat and dramatic turn against **UCB Game of the Scene** (`references/ucb-comedy-engine.md`) and the **48-Rule AI Trope Ban** (`references/ai-trope-banlist.md`):

### 1. UCB Same-Game Integrity Check
- [ ] **One-Game Audit:** Highlight every joke/ironic beat. Do 100% of them prove the *same* Controlling Premise / First Unusual Thing (FUT)? Delete any orphan gag or second unrelated game.
- [ ] **Straight-Man Check:** Is Base Reality / every Setup delivered deadpan with zero winking, sarcastic adjectives, or *"spoiler alert / yikes"* telegraphing?
- [ ] **3-Beat Escalation Order:** Do Beat 1 (everyday scale) → Beat 2 (10× stakes) → Beat 3 (absurd apex) escalate the *exact same* broken logic? If Beat 2 peaks early or Beat 3 feels smaller, reorder or cut.
- [ ] **Filter-Friction Check:** Does every act turn pair at most **2 contrasting Kid Filters** across the Sanity Line (Straight Man vs. Absurd/Greed/Petty)? Kill "Crazy Town" (no straight man) and "Lecture Mode" (two sensible voices agreeing).

### 2. End-on-the-Funniest-Word & Punchline Craft
- [ ] **Final-Syllable Payload:** Does the funniest/most shocking noun, number, or callback occupy the **final 1–2 spoken words** of the turn?
  - *FAIL:* `"They charged you six bucks for Shrek when you forgot it under your car seat for three days."`
  - *PASS:* `"Six bucks to rescue Shrek!"` `[DOUBLE-TAKE] [BEAT 0.4s]`
- [ ] **Zero Joke-Explaining Tails (`TAIL-01..06`):** Immediately after a punchline lands, **shut up**. Cut *"Let that sink in"*, *"You can't make this up"*, *"Simply put..."*, *"Which meant that..."*, *"Big oof"*.
- [ ] **Zero Banned AI Comedy Tropes:** Zero puns (`PUN-01..06`), zero meta-commentary (`META-01..06`), zero symmetrical Rule-of-Three stand-up lists (`ROT-01..06`), zero SAT-essay register (`VOICE-01..06`).
- [ ] **Callback Payoff:** At least 1–2 concrete props/images from the opening 20 seconds return in the finale with reversed meaning.

### 3. Rhythm, Interruptions & Silence Check
- [ ] **Ping-Pong Velocity:** At least **1 rapid `--` cut-off per 45–60s** in multi-voice scripts, each carrying a hidden `<!-- tts: "..." -->` sacrificial tail (2–3 natural completion words) and paired with `[CUT-OFF]` on the very next turn.
- [ ] **Earned Silence Beats:** Every major thesis drop or deadpan twist gets a real beat (`[BEAT 0.4s]`, `[STARE 0.8s]`, `[BLINK]`, or pitch-black `#000000` `[BLACK_CARD]`).

---

## Persona 3: The Congruence Auditor (Eyes-Closed Comprehension & Safety)

Read Pass 2 aloud from word 1 to the final period with zero visual cues:
- [ ] **1-Sentence Premise Clarity:** Can a listener state the core ironic thesis halfway through?
- [ ] **Causal Glue (`BUT / THEREFORE`):** Does every beat connect via `BUT` or `THEREFORE` (never `"and then"` or `"meanwhile"`)?
- [ ] **McKee Value Flips:** Does every scene flip an emotional/power state (`+ → -` or `- → +`)?
- [ ] **Zero Ambiguous Pronouns (`VOICE-06`):** Never start with *"He"* / *"They"* right after naming 2+ actors — anchor by name or role (*"Carl"*, *"the Blockbuster boss"*).
- [ ] **Eyes-Closed Visuals:** Can every spoken clause be acted out by 8-year-old cartoon avatars (`pose`/`gaze`/`deform`/prop) without guessing?
- [ ] **Zero Fabrication & Legal Safety (`docs/safety.md`):** Every historical fact matches `sources.md`; zero invented quotes attributed to real people; `"charged"`/`"alleged"` used accurately; cartoon-satire framing unmistakable.

---

## Mandatory Automated Gate (`script_comedy_lint.py --strict`)

A Pass-2 script is **NOT LOCKED** until both automated gates exit `0`:

```bash
# 1. Verify Pass 1 -> Pass 2 cut >= 25% (target ~30%), breath limits <= 15w,
#    interruption pairing, and 0 hard AI trope errors:
python3 /Users/sundardas/github/bust-files/scripts/script_comedy_lint.py \
  --compare <pass1.md> <pass2.md> --strict

# 2. Verify standalone Markdown script (if revising Pass 2):
python3 /Users/sundardas/github/bust-files/scripts/script_comedy_lint.py \
  <pass2.md> --strict

# 3. Verify compiled TTS / Lip-Sync / Acting JSON before voice generation:
python3 /Users/sundardas/github/bust-files/scripts/script_comedy_lint.py \
  --check-json <episode_dialogue.json> --strict
```

If `--strict` exits non-zero, fix every reported error (`PUN-*`, `TAIL-*`, `META-*`, `ROT-*`, `THROAT-*`, `ADJ-*`, `VOICE-*`, `JARGON-*`, turn word-cap overflow, missing `<!-- tts -->` tail, or insufficient cut %) and re-run until clean.
