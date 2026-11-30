# Prototype-11 report — Trivia round 10 (EXP-023) (2026-11-30)

Produced 2026-11-30 ~01:12–01:20 UTC by a dedicated task (not the
loop run). Do NOT publish from this task — no publish script was
written and nothing was published. Trigger: the next round in the
trivia series (EXP-023), following the prototype-10 design exactly.

Pipeline: copy of the prototype-10 pipeline (SHAs verified identical
at copy time: render.py 77d5e4c7…, layout.py 13f94d05…,
synth.py 63cb5ec0…, caption.py a34ec569…, icons.py 664da9f9…), with
NO modifications — the prototype-10 design (multiple choice, Q1 as
frame 0, density, 5 s think, 1.5 s hold) is carried over unchanged.
Voice: Kokoro `af_heart`. Safe-zone checker on every frame,
including the options-overlap pair rules. 60+ s, narration + motion
+ captions.

## Video

| Video | SHA256 | Duration | WER | Safe-zone | Determinism (runB) | Black / freeze / silence |
|---|---|---|---|---|---|---|
| trivia round 10 (`trivia-quiz-round-10.mp4`) | `961a8ef4a8d0f9360a1eba73457dd11ed57daecbaeda47eba60e398c1192f276` | 111.07 s | 0.000 (0/156 words) | 3332 frames, 0 failed — PASS | byte-identical | none / none / none |

720×1280, 30 fps, H.264 + AAC (mono 24 kHz). Frame 0 is NOT blank —
frame-0 mean brightness 44.0; the first question is at full opacity
from t=0. Sampled frames (intro t=0/2, ask Q1 t=10, answer Q1 t=20,
answer Q4 t=58, think Q5 t=68, answer Q5 t=72, ask Q7 t=90, outro
t=105) show no text overlap, no cut-off text, and legible options on
every frame viewed. Frame 0 viewed at profile-grid tile size (108×192):
the question "How many continents are there on Earth?" reads clearly
and sits in the middle third (y 430–626 of the 270–860 band).
Thumbnail `trivia-quiz-round-10-thumb-t2s.jpg` (t=2 s) shows the
title card: Q1 as the big text with the "7 questions · Q5 is the
trap · Q7 counts double" subtitle above it, no overlap.

## Creative choices

Same design as EXP-022 (prototype-10), no pipeline changes:

1. **Multiple choice.** Every question shows 4 on-screen options
   (A/B/C/D) as stacked full-width buttons; the reveal marks the
   correct option green and greys the rest; the spoken line asks the
   viewer to comment their letter — in full on Q1 ("Comment A, B,
   C, or D before the reveal") and as the short form "Comment your
   letter!" on Q2–Q7. Correct-option positions spread C, B, D, A,
   B, C, A; no correct option is marked by formatting.
2. **Question as frame 0.** The intro beat shows Q1 ("How many
   continents are there on Earth?") as the big on-screen text in
   frame 0; the format name is only the small top label ("TRIVIA /
   QUIZ"). Intro wording varied vs round 9 ("Seven new questions.
   Question five is the trap" instead of "Most people miss question
   five") so the opening is not a near-duplicate of the last video.
3. **Density.** 7 questions in 111.07 s ≈ 15.9 s per question. The
   5 s think timer and the 1.5 s clean hold after each reveal are
   kept. The spoken one-sentence explanation after each reveal is
   REMOVED from the voiceover; the reveal shows the answer + a short
   on-screen "why" line (4–5 words, one line). The full explanation
   stays in the script's `explain` field and FACTCHECK.md, never
   spoken.

Kept from the proven structure: trap-by-number hook (Q5 is the
designed trap — copper is the obvious wrong guess, it is what wires
are made of), double-points finale (Q7, score out of eight: six
singles + one double), difficulty rising Q1→Q7, voiceover +
word-timed captions + safe zones, particles + stripe field
background.

Seven fresh questions, difficulty rising: Q1 continents (warm-up),
Q2 guacamole (warm-up), Q3 Saturn rings, Q4 smallest planet,
Q5 best conductor (the trap), Q6 paper invented, Q7 most native
speakers (hardest, double points). All seven verified live against
cited sources (see FACTCHECK.md); zero overlap with the 179-question
union of prototype-1..10 scripts.

## Verification numbers

- Safe-zone: 3332 frames checked, 0 failed (run A and runB alike),
  including the options-overlap pairs.
- Determinism: runB SHA256 identical to run A:
  `961a8ef4a8d0f9360a1eba73457dd11ed57daecbaeda47eba60e398c1192f276`.
- Duration 111.07 s (ffprobe 111.066 s); ffprobe counts 3331 frames
  vs 3332 written — the same known 1-frame ffprobe/encoder
  discrepancy recorded in `factory/REPORT.md`.
- blackdetect 0, freezedetect 0, silencedetect (−50 dB, 0.5 s) 0.
- WER 0.000 (0 edits / 156 ref words), tiny.en, lang en p=1.00.
  The transcript contains every question word and all 7 answer
  words at the right times (Seven 19.02 s, Avocado 31.75 s, Saturn
  44.28 s, Mercury 57.15 s, Silver 71.35 s, China 83.50 s, Mandarin
  Chinese 99.15 s). No Whisper dropouts this round — the 0.5 s
  delayed ding (prototype-10 fix) holds.
- Narration: 161 words, mix peak 0.642, rms 0.0495.
- SRT: `trivia-quiz-round-10.srt`, 16 cues (one per narration part).

## Notes and corrections

1. **Density arithmetic (round 9's report corrected).** Round 9's
   report states "7 questions in 110.46 s ≈ 13.6 s per question" —
   that division is wrong: 110.46 / 7 = 15.8 s per question, not
   13.6. The true density gain vs EXP-021 (20.3 s/question) is
   20.3 → 15.8, and round 10 matches it at 15.9. The ~90 s target
   is still not reached (111.07 s); the shortfall is structural, as
   round 9 recorded: 7 × (5 s think + 1.5 s hold) = 45.5 s fixed,
   plus intro, outro, inter-beat gaps, plus the ask narration
   itself. Recorded honestly rather than by cutting think time or
   holds.
2. **Q7 question wraps to 4 lines.** "Which language has the most
   native speakers in the world?" (55 chars) wraps to 4 lines at
   40 pt in the ask beat; the fit loop shrinks the leading so the
   block still ends above the option stack, and the safe-zone
   checker passes 0 failures. Viewed at t=90: the question and all
   four options (including "Mandarin Chinese") are legible with no
   overlap.
3. **Q1 and Q7 caveats are stated in the video's own record, not
   hidden.** Q1: seven is the standard English-language model;
   other traditions count six or five. Q6: Cai Lun is "traditionally
   credited" — earlier paper forms existed in China before him.
   Both caveats live in the explain field and FACTCHECK.md; the
   spoken lines state only the standard answers.

## What this does NOT prove

- No audience data, no retention, no comments/view — nothing about
  whether round 10 works. Judged on comments/view + completion
  after 7 days + 1,000 views, once distribution exists.
- WER 0.000 proves the narration audio matches the script, not that
  the answers are right — that is FACTCHECK.md's job.
- The density target (~90 s) was not reached (111.07 s); the
  shortfall is structural (see note 1).

## Files (prototype-11/)

- `REPORT.md` (this file), `FACTCHECK.md`
- `trivia-round-10-script.json` (script; description 200 chars,
  5 hashtags), `trivia-quiz-round-10-narration.wav`,
  `trivia-quiz-round-10-timings.json`,
  `trivia-quiz-round-10-words.json`,
  `trivia-quiz-round-10-safezone.json`,
  `trivia-quiz-round-10.mp4` (SHA 961a8ef4…),
  `trivia-quiz-round-10.srt` (16 cues),
  `trivia-quiz-round-10-thumb-t2s.jpg`,
  `runB/` (byte-identical re-render + `-safezone.json`),
  `segments/trivia-quiz-round-10/` (per-part narration WAVs),
  `frames/` (viewed sample frames incl. frame-0 tile)
- `render.py`, `layout.py`, `synth.py`, `caption.py`, `icons.py`
  (pipeline copies, byte-identical to prototype-10; prototype-10/
  untouched)
- Videos (MP4/WAV) are binary and are NOT pushed, per the standing rule.
- NOT produced: no publish script, nothing published.
