# Prototype-8 report — Synonyms round 1 (2026-11-27)

Produced 2026-11-27 ~22:17–23:00 UTC, in the main chat (subagent
production). Trigger: Mohamed's order "show me your creativity,
without risking low-quality content" (22:16 UTC) after the reference
case — the @asadquize synonyms video (9.4M views) he sent at 20:48 UTC.
**PRODUCTION ONLY: nothing was published, no TikTok account, session,
or browser was touched.** The video is ready to show Mohamed.

Pipeline: frozen copy of the round-7 pipeline (`prototype-7/` SHAs
verified identical at copy time), plus the synonyms beat, the particle
background, the think timer bar, and one caption-measurement fix (see
"Pipeline changes" and "Defect found and fixed"). Voice: Kokoro
`af_heart`. Safe-zone checker on every frame, including the
text-overlap pair rule. 60+ s, narration + motion + captions.

## Video

| Video | SHA256 | Duration | WER | Safe-zone | Determinism (runB) | Black / freeze / silence |
|---|---|---|---|---|---|---|
| synonyms round 1 (`synonyms-round-1.mp4`) | `a3155a5b93bc8f32033711869dce120e1032e563af7e906e59e7cfd9f1babe0a` | 133.86 s | 0.039 (6/154 words) | 4016 frames, 0 failed — PASS | byte-identical | none / none / none |

720×1280, 30 fps, H.264 + AAC. Frame 0 is NOT blank — the intro
title "CAN YOU FIND THE SYNONYM?" is at full opacity from t=0
(title-zone mean brightness 77.7, bright fraction 0.158). Sampled
frames (intro t=0/3, think Q1 t=12, answer Q3 t=40, ask Q7 t=80,
answer Q8 t=100, outro t=132) show no text overlap and no cut-off
text on any frame viewed.

**Motion proof (the point of this video):** during think beats, where
all text is static, frames 1 s apart still differ by mean 6.1–12.3
(3.3–11.8% of pixels changing by >10) — the particle field, the
stripe field, and the draining timer bar move every frame. The video
can never read as a static slideshow: the background is code-drawn
and animated, never a photo. (The reference used one static photo
for its whole 136 s.)

## Creative choices (ours, not a copy of the reference)

1. **New format: "Synonyms" (round 1).** 10 words, one word shown
   big with three options (A/B/C), 5-second think with a draining
   timer bar, reveal ("ANSWER" banner + the word) + a one-sentence
   why that belongs to the answer. Hook in the first 3 seconds:
   "Ten words, ten synonyms — and one of them tricks almost
   everyone."
2. **Difficulty rises through the round:** easy opener Brave, hardest
   last Ephemeral. Q7 Inflammable is the common-mistake trap (most
   people pick a negation; "inflammable" means able to burn, same as
   "flammable" — Merriam-Webster: "flammable and inflammable are
   synonyms").
3. **Correct-answer positions vary** (B,A,B,C,A,B,A,C,B,C — A:3, B:4,
   C:3, no adjacent repeats), so no positional pattern to learn.
4. **Deliberate fixes vs the reference:** narrated factory format
   (the reference has a voiceover too — see the correction below —
   but ours adds the why-sentence and the timer bar); one
   unambiguous correct answer per word (the reference's last question
   coloured all three options red — no answer at all); no spelling
   errors (the reference misspells "Well-known" as "Wel-known" and
   "Grab" as "Grap"); animated code-drawn background instead of a
   static photo; 10 words instead of 14, at a narrated pace.
5. **Background:** violet→teal gradient + moving stripe field (from
   the round-7 pipeline) + 42 drifting particles (fixed seed,
   deterministic). Title card is frame 0; subtitle "10 words · How
   many can you get?"; caption 171 chars, 5 hashtags
   (#Synonyms #Vocabulary #Quiz #English #QuizTime).

## Duration note — 133.86 s vs the ~100–115 s target

The brief set two numbers that are arithmetically incompatible for
10 questions: 5 s think × 10 (50 s) + 1.5 s post-reveal holds × 10
(15 s) + spoken questions/answers/whys (58.0 s measured) + 31 beat
gaps × 0.35 s (10.9 s) = 133.9 s. Cutting think to 3 s would hit
~114 s but would gut the format's defining mechanic (the reference
itself uses ~5 s per question and runs 136 s — our video is already
shorter than the reference). Decision: keep the 5 s think and the
1.5 s holds, ship 133.86 s, and record the trade-off here for the
parent to judge. No other target was missed: 60 s+ is satisfied by
2×.

## Pipeline changes (prototype-8 copies only; prototype-7 untouched)

1. **render.py — particles:** 42 soft dots drift upward at 8–26
   px/s with a slow sideways sway and wrap around the frame (fixed
   seed `20261127`; position is a pure function of the frame index,
   so re-renders stay byte-identical — proven by runB).
2. **render.py — synonyms ask beat** (`ask_style: "synonyms"`):
   the word big and auto-fitted (INFLAMMABLE, 12 letters, ~432 px
   at 50 pt, fits the 440 px column), then three option rows
   (letter chip in gold + option text, y 520–780, inside the safe
   box). Chip renders "WORD n" with the question icon.
3. **render.py — think beat for synonyms:** recap shows the word +
   the three options in small text, then a draining timer bar
   (x 80–520, y 600–616) that empties across the think beat, above
   the existing THINK! label and countdown digit.
4. **layout.py — new overlap pair ("option", "word"):** the two new
   text labels join the checker's pair list in the same change, per
   the standing rule. The pair never fires (fixed geometry: word at
   y ~360–410, options from y 520), but the checker now watches it.

## Defect found and fixed (pre-delivery, at root cause)

1. **Caption 1 px right-column overflow — first render failed 58
   frames.** The outro caption line's ink reached x=521 (right
   column limit 520) on frames 3848–3905 (t≈128.3–130.2 s).
   Root cause, two parts, both in `draw_caption`: (a) the right-edge
   clamp computed the ink edge 10 px short
   (`x + total_w - 10 + bb_last[0]` — the true edge is
   `x + total_w + bb_last[0]`), so the clamp saw 511 and did
   nothing; (b) a caption line's true ink width is the gap measure
   plus the first/last words' bearings (up to +2 px), so wrapping at
   the full 440 px column lets a line's ink reach 441 — a 441 px
   line cannot fit a 440 px column at all, and no clamp can fix it.
   Fix: wrap captions 2 px inside the column
   (`CAPTION_MAX_W - 2`) and centre/clamp by the true ink edges.
   Re-render: 4016 frames, 0 failed — PASS. The failed first build
   was never a deliverable (no SHA recorded for it) and was
   overwritten by the fixed render.

## WER 0.039 (6 edits / 154 ref words)

All 6 edits are Whisper tokenization/mishearing artifacts, not audio
errors — the transcript contains every question word and every answer:
"Ten"→"10" (×2, numeral normalization); "Mislead"→"Miss lead"
(split); "inflammable"→"inflamable" (spelling variant — the two
spellings are pronounced identically); "Fleeting"→"Flitting"
(near-homophone confusion). The corrected words are present in the
transcript at the right times (word timestamps checked).

## Prior work in this directory

- An earlier 5-question draft of this script existed in
  `prototype-8/` (filed 21:31 UTC, before this task) and is
  preserved untouched as
  `synonyms-round-1-script-DRAFT-5q.json`. This build follows the
  parent's 22:17 brief instead (10 questions, the listed pairs,
  title "Can You Find the Synonym?").
- **Correction to the research file:** `research/synonyms-reference-
  asadquize-2026-11-27.md` says the reference has "no narration" —
  the main agent's audio transcription (2026-11-27 ~22:07 UTC)
  proved the reference DOES have a full voiceover reading every
  question and answer. The research file itself was not edited (it
  is a filed record); the correction is recorded here and in
  MEMORY.md.
- Q2 Happy→Joyful duplicates one of the reference's 14 pairs (the
  most natural easy pair); the other 9 are fresh vs the reference.

## What this does NOT prove

- No EXP number is assigned (production only; nothing published).
  No audience data, no retention, no comments/view — nothing about
  whether synonyms works.
- The 133.86 s length is untested against retention; it is a probe,
  not a recommendation.
- WER 0.039 proves the narration audio matches the script, not that
  the synonyms are right — that is FACTCHECK.md's job.

## Files (prototype-8/)

- `REPORT.md` (this file), `FACTCHECK.md`
- `synonyms-round-1-script.json` (script; caption 171 chars, 5
  hashtags), `synonyms-round-1-script-DRAFT-5q.json` (the preserved
  earlier 5-question draft)
- `render.py` (incl. particles, synonyms ask, think timer bar,
  caption-measurement fix), `layout.py` (incl. the ("option",
  "word") pair), `synth.py`, `caption.py`, `icons.py` (pipeline
  copies; `synth.py`/`caption.py`/`icons.py` byte-identical to
  round 7)
- `synonyms-round-1.mp4` (+ `-narration.wav`, `-timings.json`,
  `-words.json`, `-safezone.json`), `runB/` (byte-identical
  re-render + `-safezone.json`), `segments/synonyms-round-1/` (per-part
  narration WAVs), `frames/` (viewed sample frames)
- Videos (MP4/WAV) are binary and are NOT pushed, per the standing
  rule. No publish script was written for this round; no EXP entries
  were added to EXPERIMENT_LOG.md.
