# TTS, Rhythm, Acting JSON Schema & Model Routing Guide

Single source of truth bridging **Writers' Room Scripts** → **`Qwen3-TTS` (MLX)** → **`Whisper` word timestamps** → **`ffmpeg` tight-trim** → **downstream visual/lip-sync pipeline** + **Model Tier & Low-Reasoning Rules**.

---

## 1. Breath Limits & The Sacrificial-Tail `--` Interruption Rule

### Hard Rhythm Caps
- **Sentences per turn:** `1–2` short sentences max (`> 2` = hard fail).
- **Word count:** **`<= 12` words target** (~4.0–4.6s at `1.10×` / `155–160 WPM`); **`15` words hard cap**.
- **`[BUILD-UP]` exception:** `16–26` words max, **max 1 per 60s**, must escalate and end on a visual turn or `[CUT-OFF]`.
- **Numbers:** Max **1 big number per turn**.
- **2.8s Deletion-Test Sync:** Any turn `> 2.8s` must trigger at least one semantic acting beat (`gaze`, `nod`, `deform`, `pose`, `expression`, `prop`/`redline`) inside the turn.
- **Interrupt velocity:** At least **1 rapid `--` cut-off exchange per 45–60s** in multi-voice formats.

### Why Raw `--` Breaks TTS (Sacrificial-Tail Protocol)
Feeding `"called late fees a friendly reminder--"` directly into `Qwen3-TTS` drops pitch into a flat period cadence. Always follow this 4-step protocol:
1. **Write a hidden sacrificial tail (`tts_text`):** Add 2–3 natural completion words so `Qwen3-TTS` holds rising mid-clause prosody on the final kept word.
   - Spoken/display `text`: `"Blockbuster called late fees a friendly reminder--"`
   - Hidden `tts_text`: `"Blockbuster called late fees a friendly reminder for busy customers."`
2. **Locate exact cut via Whisper (`mlx-community/whisper-large-v3-turbo`, `word_timestamps=True`):** Verify 0 mispronounced words on all kept words; grab end timestamp `e` of the final kept word (`"reminder"`).
3. **Slice + overlap in `ffmpeg`:**
   - Trim outgoing clip at `cut_t = word_end + 0.00..0.04s` with a `0.010s` linear micro-fade-out (`afade=t=out:st=<cut_t-0.010>:d=0.010`) — zero DC click, zero trailing breath.
   - Start incoming `[CUT-OFF]` speaker **`0.05s–0.12s` BEFORE** the previous clip finishes (`overlap_s`, default `0.08s`), ducking the outgoing tail `-3 dB` over the final `0.06s`.
4. **Lip-Sync on the SLICED WAV:** Always run lip-sync on the trimmed WAV (never the uncut sacrificial-tail WAV). On `cut_off_end: true`, hold the interrupted speaker's open-mouth shock beat (`0.12s` + `expression: "shocked"`) before settling.

---

## 2. Canonical Reaction & Silence Beats

| Script Tag | Duration | Audio / Music | Visual / Acting Execution |
|---|---|---|---|
| **`[BEAT 0.4s]`** | `0.3s–0.5s` | Dead air; music ducks `-6 dB` | Hold terminal expression + Rhubarb `X`; subtle `nod` (`angle: 6`) |
| **`[STARE 0.8s]`** | `0.7s–1.2s` | **Hard digital silence stop-down** (`0.02s` fade) | `camera: false` (held stillness), `gaze: "camera"`, `smug`/`tired` eyes, single blink at `t+0.45s` |
| **`[DOUBLE-TAKE]`** | `0.35s–0.45s` | Optional `pop`/`whoosh` (`-10 dB`) | Eyes-lead: `t+0.00s` `gaze` snaps to target → `t+0.09s` `nod` (`±12°`) + `deform: recoil` |
| **`[BLINK]`** | `0.14s` | Pure silence | Explicit `expr: "blink"` pulse (`0.13s–0.15s`) over deadpan face |
| **`[GAZE->PROP]`** | `0.25s–0.40s` | Synced `0.15s` pre-roll before prop `pop` | `gaze` shifts to prop `[gx, gy]` before `pose: "point"`/`"pointL"` arrives |
| **`[CUT-OFF]`** | `-0.05s..-0.12s` | Overlap incoming speaker (`interrupts_prev: true`) | Outgoing holds open viseme + `shocked` + `recoil`; camera `snap`/`whipR`/`whipL` |
| **`[BLACK_CARD]`** | Clip + `0.3s` tail | **100% digital silence stop-down** (zero music) | `type: "card"` **pitch-black `#000000`** + crisp white `Patrick Hand`/`Permanent Marker` typing text ONLY (zero red dash, border, vignette, or grain) |

---

## 3. Canonical Markdown & JSON Syntax

### Table-Read Markdown (Compiles Losslessly to JSON)
```markdown
### [b01 | ACT 2: LATE FEES | MS -> snap]
**BOY_HOST** *(present / smug / camera)*: Blockbuster called late fees a friendly reminder-- `{7w}`
<!-- tts: "Blockbuster called late fees a friendly reminder for busy customers." -->

### [b02 | ACT 2: INTERRUPT | MCU -> whipR]
**GIRL_SKEPTIC** *(pointL / angry / left -> hop)*: [CUT-OFF] Six bucks to rescue Shrek! [DOUBLE-TAKE] [BEAT 0.4s] `{5w}`
> SFX: pop (on "Shrek!")

### [b03 | ACT 2: PAYOFF | BLACK_CARD -> cut]
**BOY_SERIOUS** *(idle / tired / camera)*: [BLACK_CARD] Every dad with a messy minivan. [STARE 0.8s] `{6w}`
> SFX: thud (at 0.00s)
> CARD: #000000 | white handwritten | "EVERY DAD WITH A MESSY MINIVAN."
```

### Locked JSON Enums (`Qwen3-TTS` + Acting Metadata)
- **`voice_preset`:** `"BOY_INSTRUCT"` | `"BOY_SERIOUS"` | `"GIRL_SKEPTIC"`
- **`filter` (locked `ffmpeg` 48 kHz mono WAV):** `"silenceremove=start_periods=1:start_threshold=-42dB:stop_periods=-1:stop_threshold=-42dB,highpass=f=85,equalizer=f=3500:width_type=q:width=1.0:g=2.5,alimiter=limit=0.89,atempo=1.10"`
- **`acting.pose`:** `"idle"`, `"point"`, `"pointL"`, `"wave"`, `"cheer"`, `"hold"`, `"holdUp"`, `"shrug"`, `"think"`, `"facepalm"`, `"hips"`, `"panic"`, `"present"`, `"typing"`, `"salute"`, `"cross"`
- **`acting.expression`:** `"neutral"`, `"happy"`, `"smile"`, `"grin"`, `"laugh"`, `"shocked"`, `"scream"`, `"smug"`, `"tired"`, `"angry"`, `"worried"`, `"sad"`, `"cry"`, `"nervous"`, `"confused"`, `"dead"`, `"money"`, `"blink"`
- **`acting.gaze`:** `"camera"`, `"center"`, `"left"`, `"right"`, `"up"`, `"down"`, `"upLeft"`, `"upRight"`, `"downLeft"`, `"downRight"`, `"prop"`, or `[gx, gy]`
- **`acting.deform`:** `null` | `"squash"` | `"pancake"` | `"recoil"` | `"spring"` | `"deflate"` | `"hop"` (or `{ "kind", "at_word", "amp", "dur" }`)
- **`sfx`:** `null` | `"alarm"` | `"cash"` | `"ding"` | `"fall"` | `"pop"` | `"rise"` | `"stamp"` | `"thud"` | `"tick"` | `"type"` | `"whoosh"` | `"lumina:<id>"` (or `{ "name", "anchor", "gain_db" }`)
- **`card`:** `null` | `{ "type": "black_card", "bg": "#000000", "text": "...", "font": "Patrick Hand" | "Permanent Marker", "typing_sync": true, "music_stop_down": true }`

### Minimal Valid Beat Object Example
```json
{
  "id": "b01",
  "speaker": "boy_host",
  "text": "Blockbuster called late fees a friendly reminder--",
  "tts_text": "Blockbuster called late fees a friendly reminder for busy customers.",
  "word_count": 7,
  "is_buildup": false,
  "interrupts_prev": false,
  "cut_off_end": true,
  "cut_trim_s": 0.06,
  "end_payload_words": "friendly reminder",
  "acting": {
    "pose": "present",
    "expression": "smug",
    "gaze": "camera",
    "deform": null,
    "reaction_beat_s": 0.0,
    "reaction_tags": [],
    "cutoff_hold_viseme": "E"
  },
  "sfx": null,
  "card": null
}
```

### Hard JSON Compiler Gates (Checked by `--check-json --strict`)
1. `word_count == len(spoken_tokens)` and `<= 15` (unless `is_buildup: true`, `<= 26w`, max 1/60s).
2. `cut_off_end: true` MUST end `text` with `--`, supply non-null `tts_text` with sacrificial tail words, set `reaction_beat_s: 0.0`, and be followed by `interrupts_prev: true` (`overlap_s` in `[0.05, 0.12]`).
3. `card !== null` MUST enforce `bg: "#000000"` and `music_stop_down: true`.

---

## 4. Model Tier Routing & The Critical Low-Reasoning Rule

> **NON-NEGOTIABLE RULE:** Keep **Thinking / Reasoning Mode `OFF`** (or `none` / `minimal`) during **Pass 1 (Dialogue Drafting)**, **Pass 1.5 (Joke Alt-Bank)**, and **Pass 2 (30%-Cut Punch-Up)**. High reasoning turns sharp spoken comedy into symmetrical SAT essays, leaks joke-explaining tails, flattens jagged rhythm, and sanitizes concrete weirdness into safe clichés. Turn Reasoning **ON** ONLY for **Pass 0 (Fact Spine)** and **Pass 3 (Linter / Safety / Schema)**.

### Cross-Family Stage Routing Table

| Stage | Thinking / Temp | Tier 1: `$0 Local` (36 GB M4 Max) | Tier 2: Budget Open-Weight API | Tier 3: Frontier Flagship |
|---|---|---|---|---|
| **Pass 0: Fact Spine & Beat Matrix** | **ON (Med–High)** · `0.2–0.4` | `Qwen 3.8 27B` (`4-bit MLX`) | `GLM-5.2/5.3` or `DeepSeek V4` (thinking ON) | `GPT-6 Astra` (high reasoning) |
| **Pass 1: Plot / UCB Dialogue Draft** | **OFF** · `0.75–0.90` | `Gemma 4 31B` (`4-bit MLX`, ctx `<=16k`) | `Kimi K2.6/K3` (banter/callbacks) + `GLM-5.2/5.3` (multi-voice) | `Claude Opus 5` / `Fable 5.1` (evergreen) · `Sonnet 4.6` (Fast Files) |
| **Pass 1.5 (Opt): Joke Alt-Bank** | **OFF** · `0.90–1.05` | `Gemma 4 31B` | `DeepSeek V3/V4` (`deepseek-chat`) + `Kimi K2.6/K3` | `Claude Opus 5` + `DeepSeek V4` |
| **Pass 2: Independent 30%-Cut Kill-Pass** | **OFF / Minimal** · `0.45–0.65` | `Qwen 3.8 27B` (`4-bit MLX`) | `DeepSeek V3/V4` (non-reasoner) | `GPT-6 Astra` (`reasoning: none/minimal`) |
| **Pass 3: Linter, Safety & JSON Audit** | **ON (Low–Med)** · `0.0–0.1` | `Qwen 3.8 27B` | `GLM-5.2/5.3` (JSON mode) | `GPT-6 Astra` (structured outputs) |

### Runtime Switches & Local 36 GB Hygiene
- **Force Thinking OFF:** Anthropic omit `thinking` (or `type: "disabled"`); OpenAI `reasoning: { effort: "none" }`; DeepSeek `deepseek-chat` (`thinking: false`); Kimi/GLM `enable_thinking: false`; Local MLX/Ollama `/no_think` or `think: false`.
- **Never co-reside** a local 27B–31B LLM with `Qwen3-TTS`, `Whisper`, `ACE-Step`, or Remotion on 36 GB unified memory — swap `Qwen 3.8 27B` and `Gemma 4 31B` sequentially and **unload completely** (`ollama stop` / kill `mlx_lm.server`) before audio/video generation.
