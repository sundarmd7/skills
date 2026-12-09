# AI Comedy Trope Banlist (48 Rules Across 8 Failure Classes)

Machine-enforced by `/Users/sundardas/github/bust-files/scripts/script_comedy_lint.py`. Every `error` (**HARD KILL**) fails `--strict` automatically; `warn` flags escalate to `error` at `>= 3` per short cut (`<= 500w`) or `>= 1` per `250w` in full episodes.

**Preprocessing Contract:** Rules run strictly on spoken narration/dialogue (stripping Markdown headers, blueprint sections, inline stage cues `*(...)*`, bracketed tags `[BEAT 0.4s]`, and `<!-- tts -->` comments while preserving punctuation `--`, `—`, `;`, `...`).

---

## Class 1: Puns & Dad-Joke Wordplay (`PUN-01..06` — All `error`)
*Real Bust Files comedy comes from ironic predicament + concrete truth, never groaners or forced rhymes.*

| ID | Banned Pattern | BAD (AI Slop) | GOOD (Sharp Bust Files Swap) |
|---|---|---|---|
| `PUN-01` | Pun apologies (`no pun intended`, `literally and figuratively`) | *"Enron left California in the dark, literally and figuratively."* | *"Enron shut down power plants on purpose so prices spiked while grandma sat in the dark."* |
| `PUN-02` | Brand groaners (`Kodak moment`, `WeWork didn't work`, `Blockbuster got busted`) | *"WeWork just didn't work and Kodak missed its Kodak moment."* | *"WeWork signed $47B of office rent and called itself a tech company."* |
| `PUN-03` | Money clichés (`didn't make cents`, `laughing all the way to the bank`, `broke the bank`) | *"MoviePass's $10 plan didn't make any cents."* | *"MoviePass paid $14 for your ticket and charged you $10 — burning $4 every show."* |
| `PUN-04` | Sitcom groaner tags (`Talk about a...`, `I guess you could say`, `if you will`) | *"No password on customer cash — talk about a bad investment!"* | *"FTX hid $8B of customer cash in a spreadsheet named 'weird Korean account.'"* |
| `PUN-05` | Forced rhymes & padding (`if you please`, `sealed their doom`, `from hero to zero`) | *"Theranos went from hero to zero and sealed their doom."* | *"One 24-year-old lab worker caught them running tests on disguised Siemens machines."* |
| `PUN-06` | Dead topic metaphors (`bleeding money`, `recipe for disaster`, `crashed and burned`, `sinking ship`) | *"Enron cooked the books, a recipe for disaster."* | *"Enron hid $600M of debt inside fake side-companies named after Star Wars characters."* |

---

## Class 2: Joke-Explaining Tails (`TAIL-01..06`)
*Shut up on the punchline. Never tack on an extra clause explaining why it's funny.*

| ID | Sev | Banned Pattern | BAD (AI Slop) | GOOD (Sharp Swap) |
|---|---|---|---|---|
| `TAIL-01` | `error` | Post-punchline restaters (`Let that sink in`, `Yes, you heard that right`, `In other words`) | *"Fifty million every three days. Let that sink in."* | *"Until you realize Blockbuster made fifty million every three days."* `[BEAT 0.4s]` |
| `TAIL-02` | `error` | Irony labels (`The irony?`, `You can't make this up`, `The funny part is`) | *"Nikola rolled its truck downhill. You can't make this up!"* | *"Nikola towed its electric truck up a Utah hill and let gravity drive the commercial."* |
| `TAIL-03` | `error` | Moralizing tails (`And the rest is history`, `It didn't end well`, `Doomed from the start`) | *"Carl brought late fees back, and the rest is history."* | *"He brought late fees back. Customers walked out and never returned."* |
| `TAIL-04` | `warn` | Safety-blanket follow-ups (`Simply put,`, `Which meant that`, `Basically,`) | *"Phone shows during lockdown. Simply put, nobody commuted."* | *"They built a subway app — and launched it the week the world locked inside."* |
| `TAIL-05` | `warn` | Mid-sentence burial (`>=22w` sentence trailing `, which`/`meaning`/`proving` + `>=8w`) | *"Laughed at Netflix, which shows how arrogant bosses get when profits look safe."* | *"Like selling a lemonade stand to Coca-Cola. The boss tried not to laugh — and failed."* |
| `TAIL-06` | `error` | Cringe sitcom reactions (`Awkward.`, `Yikes.`, `Big oof.`, `Not a great look.`, `Bold strategy.`) | *"Wirecard's $2B vault didn't exist. Big oof."* | *"Auditors flew to Manila. The teller said Wirecard didn't even have an account."* |

---

## Class 3: Meta-Commentary Clichés (`META-01..06`)
*Never tell the viewer how to react or talk about the video inside the video.*

| ID | Sev | Banned Pattern | BAD (AI Slop) | GOOD (Sharp Swap) |
|---|---|---|---|---|
| `META-01` | `error` | Marvel/TikTok quips (`Plot twist:`, `Spoiler alert:`, `Well, that just happened`, `Fun fact:`, `Wait for it`) | *"Plot twist: Madoff never bought a stock!"* | *"For seventeen years, Bernie Madoff never bought a single stock."* |
| `META-02` | `error` | Reddit narrator meme (`Narrator: it did not`, `Record scratch`, `You're probably wondering`) | *"Sam said funds were safe. Narrator: they were not."* | *"Sam tweeted money was 'fine.' Two days later, eight billion vanished."* |
| `META-03` | `error` | Podcast crutches (`Let's be real`, `Here's the kicker`, `Believe it or not`, `Here's the crazy part`) | *"Let's be real, here's the kicker: Sears mailed houses."* | *"A century before Amazon, Sears mailed entire two-story houses in crates."* |
| `META-04` | `error` | Video-essay filler (`In this video`, `Let's dive in`, `Let's unpack this`, `Quick footnote`) | *"In this video, let's unpack how Toys 'R' Us died."* | *"Toys 'R' Us was already choking on five billion of someone else's debt."* |
| `META-05` | `error` | Puppeteering rhetoricals (`What could possibly go wrong?`, `Famous last words`, `Crazy, right?`) | *"Borrowed $30 for every $1. What could possibly go wrong?"* | *"Borrowed $30 for every $1 — so a 3% housing dip erased the whole bank."* |
| `META-06` | `warn` | ChatGPT tic (`It wasn't just X — it was Y`, `more than just a...`) | *"Not just a bad decision — a masterclass in failure."* | *"Blockbuster didn't lose to Netflix. They died for six-dollar Shrek fines."* |

---

## Class 4: Symmetrical Rule-of-Three Stand-Up Lists (`ROT-01..06`)
*Kill LinkedIn/open-mic triplets (`A, B, and [quirky Z]`). Commit to one concrete visual image.*

| ID | Sev | Banned Pattern | BAD (AI Slop) | GOOD (Sharp Swap) |
|---|---|---|---|---|
| `ROT-01` | `error` | `X, Y, and a whole lot of Z` / `with a side of` / `healthy dose of` | *"Beanbags, Adderall, and a whole lot of stolen cash."* | *"A thirty-year-old in cargo shorts wired $8B out of a Bahamas penthouse."* |
| `ROT-02` | `error` | Abstract morality triplets (`greed, ego, and hubris`, `smoke, mirrors, and lies`) | *"Collapsed under greed, ego, and hubris."* | *"Booked ten years of fake future profit today and took real cash bonuses."* |
| `ROT-03` | `error` | LinkedIn staccato (`No X. No Y. Just Z.`) | *"No product. No lab. Just Silicon Valley hype."* | *"Raised $9B for a blood box that secretly mailed samples down the street."* |
| `ROT-04` | `error` | `Equal parts / Part X, part Y, all Z` | *"Part cult leader, part broker, all chaos."* | *"Walked barefoot into Wall Street meetings handing out tequila shots."* |
| `ROT-05` | `warn` | Triplet cadence overuse (`>= 2` three-item `X, Y, and Z` lists per 120w) | Stacked triplets every two sentences. | Vary 1-item punches and 2-item sharp contrasts. |
| `ROT-06` | `warn` | Bathetic `two serious + one quirky prop` list | *"Subprime loans, derivatives, and an overpriced espresso machine."* | *"Stuffed $600B of bad home loans onto the books while taking $480M in bonuses."* |

---

## Class 5: Corporate / YouTube Throat-Clearing (`THROAT-01..06` — All `error`)
- `THROAT-01`: Clickbait ramp-ups (`Buckle up`, `Strap in`, `Grab your popcorn`).
- `THROAT-02`: Omniscient time-skips (`Fast forward to`, `Little did they know`, `Unbeknownst to`, `Enter [Name]`).
- `THROAT-03`: News-anchor melodrama (`In a shocking turn of events`, `sent shockwaves through`, `house of cards came crashing down`).
- `THROAT-04`: Wikipedia chronology (`Founded in 1985`, `Our story begins in`, `To understand how... we have to go back to`).
- `THROAT-05`: Empty `"AND THEN"` transitions (`Now let's talk about`, `But wait, there's more`, `Furthermore`, `And then,`).
- `THROAT-06`: Cold-open greetings (`Hey guys`, `Welcome back`, `Have you ever wondered`, `Imagine a world` in first 30 words).

---

## Class 6: Generic Intensifiers Replacing Concrete Visuals (`ADJ-01..06`)
- `ADJ-01` (`error`): Empty adverbs (`utterly`, `literally`, `absolutely`, `completely`, `totally`, `truly`, `exponentially`).
- `ADJ-02` (`error`): Hype-bro adjectives (`insane`, `mind-blowing`, `jaw-dropping`, `bonkers`, `unthinkable`, `game-changing`).
- `ADJ-03` (`error`): Disaster clichés (`catastrophic`, `trainwreck`, `dumpster fire`, `cautionary tale`, `perfect storm`, `epic fail`).
- `ADJ-04` (`error`): Vague quantities (`a lot of money`, `huge sums`, `massive amounts`, `countless`, `plethora`).
- `ADJ-05` (`warn`): Intensifier density spike (`>= 2` hype words in 15w window, or `> 0.8` per 100w).
- `ADJ-06` (`warn`): Abstract judgment endings (`was a terrible/bad/crazy idea/mistake/disaster`). → **Swap for a physical picture.**

---

## Class 7: Same-Voice Flattening (`VOICE-01..06`)
- `VOICE-01` (`error`): SAT vocabulary (`subsequently`, `ubiquitous`, `ostensibly`, `precipitated`, `exacerbated`, `paradigm`, `myopic`, `egregious`).
- `VOICE-02` (`error`): Written-prose tics (semicolons `;`, `respectively`, `the former`/`the latter`, `thereby`, `wherein`, double em-dashes).
- `VOICE-03` (`warn`): Monotone sentence-length wall (`5` consecutive sentences with word-count std-dev `< 3.0`, avg `> 21w`, or any sentence `> 32w`).
- `VOICE-04` (`warn`): TED-Talk Skeptic Kid (secondary voice averages `> 14w`/turn or lacks questions/contractions).
- `VOICE-05` (`warn`): Press-release quotes (`> 20w` dialogue with zero contractions + formal `however`/`cannot`).
- `VOICE-06` (`warn`): Ambiguous pronoun soup (starting with `He`/`She`/`They` right after naming 2+ actors).

---

## Class 8: Spoken Accounting / Citation Jargon (`JARGON-01..06` — All `error`)
- `JARGON-01`: Regulatory citations (`SEC Form 10-K`, `line 14`, `S-1 filing`, `earnings call`, `according to their filing`) → keep in `sources.md`!
- `JARGON-02`: Wall Street alphabet soup (`EBITDA`, `CAGR`, `non-GAAP`, `EPS`, `YoY`, `LBO`, `CDO`, `MBS`, `ARR`, `SPAC`).
- `JARGON-03`: Accounting-textbook nouns (`fiduciary duty`, `cannibalization`, `operating margin`, `shareholder equity`, `mark-to-market`, `SPV`, `amortization`).
- `JARGON-04`: MBA buzzwords (`activist investor`, `synergies`, `monetization strategy`, `unit economics`, `value proposition`, `headwinds`).
- `JARGON-05`: Courtroom legalese (`indicted on X counts`, `pursuant to`, `Sarbanes-Oxley`, `misappropriation of funds`). Keep `"charged"`/`"alleged"` in plain English!
- `JARGON-06`: Stacked-numbers overload (`>= 3` financial numbers in 1 sentence = `error`; `2` without tight A-vs-B contrast = `warn`).

---

## Automated Verification Command
```bash
python3 /Users/sundardas/github/bust-files/scripts/script_comedy_lint.py <script.md> --strict
```
