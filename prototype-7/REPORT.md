# Prototype-7 report — Day-7 round-7 production (2026-11-27)

Produced NOW, 2026-11-27 ~14:11–14:42 UTC, in the main chat (subagent
production + coordinator verification) — NOT at the 19:45 loop run.
Trigger: Mohamed's order "solutions now, no talk" (14:03 UTC) after
his diagnosis that the browser carries a shadowban and the account is
dead. **Publishing was HELD by his order (STATE.md item 22) until 18:40 UTC, when he ordered publishing resumed — EXP-019 (Two Truths and a Lie round 1) published 18:51:30 UTC after the 4.1 qualifier fix (see "Fix (EXP-019)"). The trivia and riddle round-7 videos remain unpublished; no EXP numbers are assigned to them.**
The three videos are ready the moment publishing resumes.

Pipeline: frozen copy of the round-6 pipeline
(`prototype-6/` SHAs verified identical at copy time), plus ONE
backward-compatible change to `render.py` (see "Pipeline change").
Voice: Kokoro `af_heart`. Safe-zone checker on every frame, including
the text-overlap pair rule. 60+ s each, narration + motion + captions.

## Videos

| Video | SHA256 | Duration | WER | Safe-zone | Determinism (runB) | Black / freeze / silence |
|---|---|---|---|---|---|---|
| trivia round 7 (`trivia-quiz-round-7.mp4`) | `fd45b2b5b35548b71fd4141fb96e6ba6140288ebe74d3a14e3b6c4f498904615` | 95.28 s | 0.000 (0/178 words) | 2859 frames, 0 failed — PASS | byte-identical | none / none / none |
| riddle round 7 (`riddle-round-7.mp4`) | `69a05401b8259afe0b3172d45e6864aad2087b91cdab691295468532d368a7eb` | 88.72 s | 0.017 (3/173 words) | 2662 frames, 0 failed — PASS | byte-identical | none / none / none |
| two truths and a lie round 1 (`twotruths-round-1.mp4`) | `eb690f4b5c8c01009f3e49410d3cd7e0e8fcd486e35c5c91a2e8ec4ef6465a1e` | 146.76 s | 0.021 (7/328 words) | 4403 frames, 0 failed — PASS | byte-identical | none / none / none |

All three SHAs were independently re-verified by the coordinator
(`sha256sum` + `ffprobe` + safe-zone JSON re-read). All three are
720×1280, 30 fps, H.264 + AAC. Frame viewing (each agent read its own
frames): frame 0 is NOT blank on any video — the intro title is at
full opacity from t=0 (the blank-first-frame cover defect from rounds
1–5 is absent); no text overlap, no cut-off text on any frame viewed
(ask / think / answer / outro sampled per video).

## Fix (EXP-019) — round 4.1 qualifier, 2026-11-27 ~18:42–18:50 UTC

The round-7 twotruths build (`74ea694c…`, 145.76 s) was blocked from
publishing: round 4 statement 1 was spoken flatly — "on one faraway
planet, it rains glass" — while NASA says HD 189733b "possibly" rains
glass. The qualifier lived only in the explain field. The fix:

- Script (`twotruths-script.json`, round 4 ask part 0): display now
  "1. On one faraway planet, scientists think it rains glass." and
  speak now "Statement one: on one faraway planet, scientists think
  it rains glass." `statements[3].statements[0]` updated to match.
  The answer-4 explain field is unchanged (it already says
  "possibly"). The statement stays TRUE: scientists do think this
  (NASA Hubble, "possibly rains glass").
- `FACTCHECK.md` round 4.1 row and method note updated to record the
  fix and that the block is cleared. Script `note` field now reads
  "EXP-019 — published 2026-11-27 after the 4.1 qualifier fix."
- **Superseded build preserved first:** the old mp4 was copied to
  `twotruths-round-1-SUPERSEDED.mp4` (SHA `74ea694c…` verified) and
  the old narration/timings/words/safezone into `superseded/`. The
  old SHA is SUPERSEDED and must never be published.
- Re-built with the same pipeline (synth + caption under
  venv-inspection, render under system python3; nothing installed
  into the shared venvs): new SHA
  `eb690f4b5c8c01009f3e49410d3cd7e0e8fcd486e35c5c91a2e8ec4ef6465a1e`,
  146.76 s (+1.00 s from the two added words), 4403 frames,
  safe-zone 0 failed, runB byte-identical, black/freeze/silence 0.
- WER 0.021 (7 edits / 328 ref words) vs the corrected script. All
  7 edits are Whisper tokenization artifacts, not audio errors:
  "moonquakes"→"moon quakes", "the"→"a", "faraway"→"far away", and
  two dropped "percent" tokens. The corrected line is present in the
  transcript verbatim: "on one far away planet, scientists think it
  rains glass." Frame 0 is NOT blank — the intro title is at full
  opacity. Sampled frames (ask round 4, think, answer 4, outro) show
  the corrected line on screen with no overlap or cut-off text.
- Nothing else in `prototype-7/` changed: trivia and riddle files
  (scripts, audio, video) untouched — verified by file mtimes; only
  twotruths files, `FACTCHECK.md`, and this report were modified.
  No browser profile was touched; nothing was published by this fix
  (publishing itself is a separate step).

## What is new vs round 6

1. **New format: "Two Truths and a Lie" (round 1).** 5 rounds × 3
   statements, 5-second think, reveal ("NUMBER n IS THE LIE") + a
   one-sentence why. Hook: HOOKS.md #1 The Direct Question ("Two
   truths and a lie — can you spot the lie?"). It is a deliberate
   break from the trivia/riddle template and a content-side probe:
   it tests a different viewer job (judge, don't recall) and a
   different retention shape (the lie is revealed only after the
   think beat, so the payoff is a verdict, not a fact). Chosen over
   a second explainer or a facts round 3 because the factory has
   already probed trivia (6 rounds), riddles (6 rounds), facts (2
   rounds) and explainers (1 video) — a new *mechanic* is the
   missing probe, not another topic. Duration 145.76 s is long by
   design (5 rounds × ~24 s + intro/outro); if the format ever
   publishes, the measurement window will tell whether the length
   holds viewers — no claim is made now.
2. **Trivia round 7 hook: HOOKS.md #5 The Common Mistake.**
   Intro: "Most people get one of these wrong — the Sun question
   catches almost everyone." Q3 (the Sun is white) is the
   common-mistake slot. Single-variable test vs control EXP-011
   (trivia round 5).
3. **Riddle round 7 hook: HOOKS.md #3 The Teased Answer, adapted.**
   Intro: "Three riddles — and the answers are not what you think."
   Single-variable test vs control EXP-012 (riddle round 5).
4. **Pipeline change (render.py only): script-driven `ask_style`
   and `chip_prefix`.** The ask branch previously selected the
   progressive stack vs the single fitted question by sniffing the
   script id (`startswith("riddle")`). It now reads
   `spec.get("ask_style", <old id rule>)` and
   `spec.get("chip_prefix", <old RIDDLE/QUESTION rule>)`. The
   twotruths script sets `ask_style: "stack"`, `chip_prefix:
   "ROUND"` (chip renders "ROUND n" with the lightbulb icon).
   **Regression proof:** prototype-7 `render.py` run on the round-6
   trivia inputs reproduces `prototype-6/trivia-quiz-round-6.mp4`
   byte-identically (SHA `63e755c5…` on both; 2937 frames, 0
   safe-zone failures). Old scripts without the new fields render
   byte-identically.

## Slate (no repeats vs rounds 1–6 — checked by script, not by eye)

- **Trivia round 7:** spider legs (8) · largest organ (skin) ·
  Sun's color (white — common-mistake slot) · largest bird
  (ostrich) · sunlight travel time (~8 minutes). Difficulty rises
  through the round (easy opener, hardest last).
- **Riddle round 7:** toothbrush · bell · needle. All three are
  original wording; answers are everyday objects; no answer repeats
  rounds 1–6 (18 prior answers checked).
- **Two Truths round 1:** R1 flamingo flamboyance (T) / bananas
  grow on trees (LIE) / moonquakes (T) · R2 trees vs stars (T) /
  Great Wall visible to the naked eye (LIE) / Mars day 24h 37m (T) ·
  R3 otters hold hands (T) / lightning hotter than the Sun's surface
  (T) / penguins fly short distances (LIE) · R4 glass rain on
  HD 189733b (T — now reads "scientists think it rains glass") /
  10% of the brain (LIE) / tittle (T) · R5 Saturn
  would float (T) / Moon drifting away (T) / Sun is the largest star
  (LIE). The lie sits in a different position each round (2, 2, 3,
  2, 3) — no positional pattern to learn.
- **Dropped claims (verified but already used in earlier rounds, so
  excluded):** Canada holds 62% of the world's lakes (~880,000,
  HydroLAKES); the Shannon number (10^120 possible chess games vs
  ~10^80 atoms); the goldfish 3-second-memory myth (they remember
  weeks/months). Mercury as "only metal liquid at room temperature"
  was verified (Britannica) but dropped pre-render: Mercury was
  already an answer in round 1 ("closest planet to the Sun").

## Defects found and fixed (all pre-render, at root cause)

1. **Trivia Q2 repeated an earlier answer.** The first draft asked
   "only metal liquid at room temperature" → MERCURY, but Mercury
   was already an answer in round 1. Caught by the automated
   no-repeat check against all rounds 1–6 scripts. Replaced with
   "What is the largest organ in the human body?" → THE SKIN
   (verified: National Geographic / Cleveland Clinic — about 22
   square feet, about 8 pounds in an average adult).
2. **British spelling "metres" ×2 in the trivia script** (ostrich
   explain + facts entry). Corrected to "meters". The spoken text
   already used feet/pounds.
3. **Two Merriam-Webster definitions were paraphrases, not quotes.**
   The riddle script's bell and needle sources were corrected to
   the exact MW wording ("a hollow metallic device that gives off a
   reverberating sound when struck"; "a small slender usually steel
   instrument that has an eye for thread or surgical sutures at one
   end and that is used for sewing"). Toothbrush was already exact.
4. **Environment note (not a defect in the videos): `venv-inspection`
   has no Pillow, so `render.py` fails there**
   (`ModuleNotFoundError: No module named 'PIL'`). The brief told
   the three agents to use venv-inspection for all three scripts;
   the round-6 precedent is synth/caption under venv-inspection and
   render under system `python3` (Pillow 10.2.0 + numpy 1.26.4).
   All three renders ran under system python3. The twotruths agent
   briefly installed Pillow 13.0.0 into venv-inspection to unblock
   itself, then — on the coordinator's correction — uninstalled it
   (verified: `import PIL` fails again) and re-rendered both the
   canonical video and runB under system python3; the outputs are
   byte-identical to the venv renders, so no work was lost and the
   shared venv is back to its original state. **Standing rule for
   the next round: render.py runs under system python3; do not
   install into the shared venvs during parallel production.**
   (Whether Pillow belongs in venv-inspection permanently is a
   separate, low-priority decision — not taken now.)

## What this does NOT prove

- EXP-019 now exists for the fixed two-truths video (see "Fix
  (EXP-019)" above). The trivia and riddle round-7 videos still have
  no EXP numbers (publishing HELD). No audience data, no retention,
  no comments/view — nothing about whether trivia round 7, riddle
  round 7, or the new format works.
- The new format's 146.76 s length is untested against retention;
  it is a probe, not a recommendation.
- The regression test proves the `ask_style`/`chip_prefix` change
  is backward-compatible for the trivia branch; it does not prove
  anything about audience response.
- WER 0.000–0.018 proves the narration audio matches the scripts,
  not that the facts are right — that is FACTCHECK.md's job.

## Files (prototype-7/)

- `REPORT.md` (this file), `FACTCHECK.md`
- `trivia-script.json`, `riddle-script.json`,
  `twotruths-script.json` (scripts; captions 225 / 208 / 199
  chars, 5 hashtags each, distinct)
- `render.py` (incl. the `ask_style`/`chip_prefix` change),
  `layout.py`, `synth.py`, `caption.py`, `icons.py` (pipeline
  copies; `layout.py`/`synth.py`/`caption.py`/`icons.py`
  byte-identical to round 6)
- `trivia-quiz-round-7.mp4` (+ `-narration.wav`, `-timings.json`,
  `-words.json`, `-safezone.json`), `runB-trivia/`
- `riddle-round-7.mp4` (+ `-narration.wav`, `-timings.json`,
  `-words.json`, `-safezone.json`), `runB-riddle/`
- `twotruths-round-1.mp4` (+ `-narration.wav`, `-timings.json`,
  `-words.json`, `-safezone.json`), `runB-twotruths/`,
  `twotruths-round-1-SUPERSEDED.mp4` + `superseded/` (the blocked
  pre-fix build, SHA `74ea694c…` — never publish),
  `frames-twotruths-fix/` (verified frames for the EXP-019 fix)
- `regression-check/` (round-6 trivia re-render under the new
  render.py — byte-identical to prototype-6)
- `evidence/`, `evidence-trivia7/`, `frames-twotruths/` (viewed
  frames), `segments/` (per-part narration WAVs)
- Videos (MP4/WAV) are binary and are NOT pushed, per the standing
  rule. No publish script was written for this round (publishing
  HELD); no EXP entries were added to EXPERIMENT_LOG.md.
