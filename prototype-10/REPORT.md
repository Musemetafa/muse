# Prototype-10 report — Trivia round 9 (EXP-022) (2026-11-29)

Produced 2026-11-29 ~01:50–02:20 UTC by a dedicated task (not the
loop run). Do NOT publish from this task — no publish script was
written and nothing was published. Trigger: the competitor design
study's top 3 upgrades
(`research/facebook-competitor-design-study-2026-11-29.md` §8).

Pipeline: copy of the prototype-9 pipeline (SHAs verified identical
at copy time: render.py 0d760bcd…, layout.py b36c2b06…, synth.py
2ee1658c…, caption.py a34ec569…, icons.py 664da9f9…), then modified
for the three upgrades (see "Pipeline changes"). Voice: Kokoro
`af_heart`. Safe-zone checker on every frame, including the new
options-overlap pair rules. 60+ s, narration + motion + captions.

## Video

| Video | SHA256 | Duration | WER | Safe-zone | Determinism (runB) | Black / freeze / silence |
|---|---|---|---|---|---|---|
| trivia round 9 (`trivia-quiz-round-9.mp4`) | `565f3f5fc5f961eea8b35b5c8661b78167fa2a4f43239ac1e91195311f231fc3` | 110.46 s | 0.050 (8/161 words) | 3314 frames, 0 failed — PASS | byte-identical | none / none / none |

720×1280, 30 fps, H.264 + AAC (mono 24 kHz). Frame 0 is NOT blank —
frame-0 mean brightness 45.0; the first question is at full opacity
from t=0. Sampled frames (intro t=0/3, ask Q1 t=10, answer Q1 t=20, answer Q4
t=57.5, think Q5 t=68, answer Q5 t=71.5, ask Q7 t=90, outro t=105)
show no text overlap, no cut-off text, and legible options on every
frame viewed. Frame 0 viewed at profile-grid tile size (108×192): the
question "How many colors are in a rainbow?" reads clearly and sits
in the middle third (y 430–626 of the 270–860 band).

## Creative choices — the evolution (user directive: do not freeze the template)

The three upgrades from the design study, as implemented:

1. **Multiple choice (Upgrade 1).** Every question shows 4 on-screen
   options (A/B/C/D) as stacked full-width buttons in the body zone;
   the reveal marks the correct option green and greys the rest; the
   spoken line asks the viewer to comment their letter — in full on
   Q1 ("Comment A, B, C, or D before the reveal") and as the short
   form "Comment your letter!" on Q2–Q7 (the letters stay on screen
   every question, so the mechanic is never ambiguous). The options
   also fill the empty lower half of the frame (study Gap 5). The
   layout checker gained the options-overlap pair rules
   (option/question, option/caption, why/caption, why/option).
   Correct-option positions spread B, D, A, C, D, C, B; no correct
   option is marked by formatting.
2. **Question as frame 0 (Upgrade 2).** The intro beat shows Q1 ("How
   many colors are in a rainbow?") as the big on-screen text in frame
   0; the format name is only the small top label ("TRIVIA / QUIZ").
   There is no static "GENERAL KNOWLEDGE QUIZ" title card as the
   opening frame (the title string stays in the script for the
   record). The spoken hook stays as written (trap-by-number: "Most
   people miss question five — and question seven counts double").
   The intro question auto-fits to at most 3 lines (see "Defects
   found and fixed").
3. **Density (Upgrade 3).** 7 questions in 110.46 s ≈ 13.6 s per
   question (EXP-021: 20.3 s per question — 33% denser). The 5 s
   think timer and the 1.5 s clean hold after each reveal are kept.
   The spoken one-sentence explanation after each reveal is REMOVED
   from the voiceover; the reveal shows the answer + a short
   on-screen "why" line (4–6 words, one line). The full explanation
   stays in the script's `explain` field and FACTCHECK.md, never
   spoken.

Kept from the proven structure: trap-by-number hook (Q5 is the
designed trap — Mercury is the obvious wrong guess), double-points
finale (Q7, score out of eight: six singles + one double), difficulty
rising Q1→Q7, voiceover + word-timed captions + safe zones, particles
+ stripe field background.

Seven fresh questions, difficulty rising: Q1 rainbow colors (warm-up),
Q2 heart (warm-up), Q3 H2O, Q4 kangaroo/Australia, Q5 hottest planet
(the trap), Q6 first iPhone year, Q7 iron/Fe (hardest, double
points). All seven verified live against cited sources (see
FACTCHECK.md); zero overlap with the 45-question union of
prototype-1..9 scripts.

## Pipeline changes (prototype-10/ only; prototype-9/ untouched)

- `layout.py`: new overlap pairs — ("option","question"),
  ("option","caption"), ("why","caption"), ("why","option").
- `render.py`:
  - Intro: renders the first question (beats[1] ask text) as the
    title image instead of the static format title, capped at 3
    lines (`_title_image(..., max_lines=3)`).
  - Ask (options): question at 40 pt bold fitted to end at or above
    y=500, then 4 stacked option buttons (x 80–520, 64 px high,
    12 px gap, ending y=812). At 50 pt every round-9 question wraps
    to 3–4 lines and cannot fit above the stack; at 40 pt all seven
    wrap to at most 3 lines.
  - Think (options): question + four lettered options recap, then a
    draining timer bar above THINK! (as in the synonyms think beat).
  - Answer (options): the reveal IS the option stack (correct green,
    rest grey, correct recorded as both "answer" and "option"), plus
    the auto-fit one-line "why" line at y=740, clear of the one-line
    caption (top y=788).
  - `synth.py`: the reveal ding now starts 0.5 s into the answer
    beat instead of on top of the spoken answer (see "Defects").
- `synth.py` and `caption.py` otherwise unchanged; they only read
  the `speak` field, so the new `options`/`correct`/`why` fields
  needed no changes there.

## Verification numbers

- Safe-zone: 3314 frames checked, 0 failed (run A and runB alike),
  including the new options-overlap pairs.
- Determinism: runB SHA256 identical to run A:
  `565f3f5fc5f961eea8b35b5c8661b78167fa2a4f43239ac1e91195311f231fc3`.
- Duration 110.46 s (ffprobe 110.463 s); ffprobe counts 3313 frames
  vs 3314 written — the same known 1-frame ffprobe/encoder
  discrepancy recorded in `factory/REPORT.md`.
- blackdetect 0, freezedetect 0, silencedetect (−50 dB, 0.5 s) 0.
- WER 0.050 (8 edits / 161 ref words), tiny.en, lang en p=1.00. The
  spoken topic ("Seven questions") survives Whisper at t=0.0 s. The
  phrase "general knowledge quiz" itself is not spoken in this round
  (same as EXP-021 — it lives in the description's first line and
  the format label), so no Whisper survival is claimed for it.
- Narration: 166 words, mix peak 0.653, rms 0.0494.

## WER 0.050 — what the 8 edits are

All 8 are Whisper tokenization/mishearing artifacts, not audio
errors. The transcript contains every question word and 6 of the 7
answer words at the right times (Seven 18.96 s, The heart 32.44 s,
H2O 45.86 s, Venus 70.84 s, Two thousand seven 83.3–84.9 s, Iron 99.5 s).
The one exception is "Australia.": Whisper tiny.en drops it from the
full-track transcript, but the isolated segment
(`segments/trivia-quiz-round-9/beat12_part0.wav`) transcribes as
"Australia." and carries normal speech energy (rms 0.069, peak
0.43), and the mixed track has speech energy across the answer-4
window (rms 0.08–0.14 at 56.92–57.8 s). The word is in the audio;
Whisper's full-track segmentation drops the short isolated word.
The caption renderer falls back to time-based reveal when no Whisper
word matches a part, so "Australia." still captions in the answer-4
beat — verified by viewing the t=57.5 frame (the word is visible in
the caption band, faint while sounding and highlighted as it
completes, per the pre-existing fallback timing).

## Defects found and fixed

1. **Intro title struck through the caption (first render: 133/3314
   frames failed safe-zone).** Q1 at 64 pt wraps to 4 lines, so its
   title image ran to y=720 and overlapped the 3-line intro caption
   (top y=704). Fixed by capping the intro question at 3 lines
   (`max_lines=3` — it now renders at 56 pt, ending y=626, 78 px
   clear of the caption). Re-render: 0 failed.
2. **Reveal ding masked short answers (first synth).** The on-beat
   ding overlapped the single-word answers; Whisper dropped
   "Australia." and "Two thousand seven." from the first transcript
   (WER 0.075). Fixed by starting the ding 0.5 s into the answer
   beat, after the word lands. Re-synth + re-caption: WER 0.050 and
   "Two thousand seven." survives. "Australia." is still dropped by
   full-track Whisper (see WER section) — proven to be a Whisper
   segmentation artifact, not missing audio.
3. **Duration over the nominal ~90 s target.** The first synth ran
   128.15 s. Trimmed the ask speaks (short comment form on Q2–Q7,
   shorter Q5/Q7 frames, shorter outro) to 110.46 s. The remaining
   gap to ~90 s is structural, not trimmable without breaking the
   study's own rules: 7 × (5 s think + 1.5 s hold) = 45.5 s fixed,
   plus ~6.6 s intro, ~8.5 s outro, ~7.7 s inter-beat gaps, plus the
   ask narration itself. Density still improved 20.3 → 13.6 s per
   question. Recorded honestly here rather than by cutting think
   time or holds.

## Superseded renders (never publish these)

- The first render (safe-zone FAIL, 133/3314 frames) was overwritten
  by the corrected re-render before its SHA was recorded — its SHA
  is therefore NOT on file; do not go looking for it as a publish
  candidate. The file it wrote is gone, replaced by the passing
  render above.
- The first narration mix (ding on the answer beat, WER 0.075) was
  likewise overwritten by the re-synth; no SHA is recorded for it.
- runB (`runB/trivia-quiz-round-9.mp4`) is byte-identical to the
  final render, not a superseded render.

## What this does NOT prove

- No audience data, no retention, no comments/view — nothing about
  whether round 9's upgrades work. Per the study (§8), each upgrade
  is a probe under the experiment protocol, judged on comments/view
  + completion after 7 days + 1,000 views, once distribution exists.
- WER 0.050 proves the narration audio matches the script, not that
  the answers are right — that is FACTCHECK.md's job.
- The density target (~90 s) was not reached (110.46 s); the
  shortfall is structural (see defect 3), and the density gain is
  still real and measured.

## Files (prototype-10/)

- `REPORT.md` (this file), `FACTCHECK.md`
- `trivia-round-9-script.json` (script; caption 199 chars, 5 hashtags),
  `trivia-quiz-round-9-narration.wav`, `trivia-quiz-round-9-timings.json`,
  `trivia-quiz-round-9-words.json`, `trivia-quiz-round-9-safezone.json`,
  `trivia-quiz-round-9.mp4` (SHA 565f3f5f…), `runB/` (byte-identical
  re-render + `-safezone.json`), `segments/trivia-quiz-round-9/` (per-part
  narration WAVs), `frames/` (viewed sample frames incl. frame-0 tile)
- `render.py`, `layout.py`, `synth.py`, `caption.py`, `icons.py`
  (pipeline copies, modified as listed above; prototype-9/ untouched)
- Videos (MP4/WAV) are binary and are NOT pushed, per the standing rule.
- NOT produced: no publish script, nothing published.
