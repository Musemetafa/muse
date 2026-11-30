# Prototype-9 report — Trivia round 8 (EXP-021) (2026-11-29)

Produced 2026-11-29 ~00:00–00:12 UTC by a dedicated task (not the loop run).
Trigger: Mohamed's order "تابع العمل ونشر لماذا توقفت" (continue work and
publish — why did it stop) after the 72 h Branch B pause was lifted by his
order 2026-11-28 ~22:18 UTC: produce AND publish EXP-021 NOW, do not wait
for the 01:45 loop run. This task owns EXP-021 end-to-end (build + TikTok
publish from the local browser, profile3); the 01:45 loop run must NOT
duplicate it (recorded in STATE.md).

Pipeline: byte-identical copy of the prototype-8 pipeline (SHAs verified
identical at copy time: render.py 0d760bcd…, layout.py b36c2b06…), no
pipeline changes. Voice: Kokoro `af_heart`. Safe-zone checker on every
frame, including the text-overlap pair rule. 60+ s, narration + motion +
captions.

## Video

| Video | SHA256 | Duration | WER | Safe-zone | Determinism (runB) | Black / freeze / silence |
|---|---|---|---|---|---|---|
| trivia round 8 (`trivia-quiz-round-8.mp4`) | `a858e1897c84c3462fd093ebe19f1ee8c1ed962537591d7c413f4de921188986` | 101.54 s | 0.074 (14/190 words) | 3047 frames, 0 failed — PASS | byte-identical | none / none / none |

720×1280, 30 fps, H.264 + AAC (mono 24 kHz). Frame 0 is NOT blank — the
intro title "GENERAL KNOWLEDGE QUIZ" is at full opacity from t=0 (frame 0
mean brightness 43.8; title-zone bright). Sampled frames (intro t=0/3,
ask Q1 t=9, ask Q3 t=40, ask Q4 think t=66, ask Q5 t=80, outro t=100)
show no text overlap and no cut-off text on any frame viewed.

## Creative choices — the evolution (user directive: do not freeze the template)

1. **Hook names the trap by number.** Instead of the generic "one catches
   almost everyone" (rounds 1–3), the intro says: "Five questions. Most
   people miss question four — and question five counts double. How many
   can you get right?" The viewer is told exactly where the trap is, which
   is the dare: stay to see if you beat Q4.
2. **Double-points finale structure.** Q5 is announced as counting double
   ("Question five — the last one, and it counts double") and the outro
   scores it that way ("That is your score out of five — with question
   five worth double"). A small structural change: the round now has a
   climax, not five equal questions.
3. **Five fresh questions, difficulty rising:** Q1 pancreas/insulin
   (warm-up), Q2 Ganymede (largest moon), Q3 minutes in a week
   (10,080 — a big-number surprise), Q4 Canada lakes (the common-mistake
   trap — most people guess the USA, Russia, or Finland), Q5 mercury
   liquid metal (hardest, double points). All five verified live against
   cited sources (see FACTCHECK.md); zero overlap with the 80-question
   union of prototype-1..8 scripts.
4. **Kept from the proven structure:** 5 questions, 5 s think, 1.5 s
   post-reveal holds, voiceover + captions + safe zones, particles +
   stripe field background, 101.54 s (in the proven ~95–110 s trivia
   range, unlike the 133.86 s synonyms round).

## Pipeline changes

None. prototype-9/ is a byte-identical copy of the prototype-8 pipeline
files (render.py, layout.py, synth.py, caption.py, icons.py). The only
differences are the script JSON and the output files.

## Runbook note (not a video defect)

The first render attempt failed immediately: `venv-inspection` python has
kokoro_onnx and faster_whisper but NO Pillow (`ModuleNotFoundError: No
module named 'PIL'`). The render ran correctly with system python3 (PIL
10.2.0, numpy 1.26.4). Rule: synth.py + caption.py run under
`~/workspace/venv-inspection/bin/python`; render.py runs under system
`python3`. (Earlier prototypes were rendered with a python that had PIL;
the venv split is new — record it here so the next run does not repeat
the miss.)

## WER 0.074 (14 edits / 190 ref words)

All 14 edits are Whisper tokenization/mishearing artifacts, not audio
errors — the transcript contains every question word and every answer,
with word timestamps at the right times (pancreas 17.58 s, Ganymede
34.38 s, Canada 67.44 s, Mercury 87.24 s; "10,080" transcribed as digits
at 48.64 s): "Its"→"It's", "10,080"→"10." at the Q5 answer (Whisper
heard a fragment before "Mercury"), numeral normalization. The corrected
words are present in the transcript at the right times.

## What this does NOT prove

- No audience data, no retention, no comments/view — nothing about
  whether round 8 works. This is the re-test publish after the pause
  (Branch B); the +24 h traffic read decides whether the pause changed
  anything. Per the M7 tree, one video never decides a format.
- WER 0.074 proves the narration audio matches the script, not that the
  answers are right — that is FACTCHECK.md's job.

## Files (prototype-9/)

- `REPORT.md` (this file), `FACTCHECK.md`
- `trivia-round-8-script.json` (script; caption 207 chars, 5 hashtags),
  `trivia-quiz-round-8-narration.wav`, `trivia-quiz-round-8-timings.json`,
  `trivia-quiz-round-8-words.json`, `trivia-quiz-round-8-safezone.json`,
  `trivia-quiz-round-8.mp4` (SHA a858e189…), `runB/` (byte-identical
  re-render + `-safezone.json`), `segments/trivia-quiz-round-8/` (per-part
  narration WAVs), `frames/` (viewed sample frames)
- `render.py`, `layout.py`, `synth.py`, `caption.py`, `icons.py`
  (pipeline copies, byte-identical to prototype-8)
- Videos (MP4/WAV) are binary and are NOT pushed, per the standing rule.
