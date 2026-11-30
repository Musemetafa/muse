# Prototype 3 — Day-3 round-3 scripts (scripts only, not yet rendered)

**Date:** 2026-11-23 ~20:30 UTC (research run, ahead of the 01:45 loop)
**Status: RE-RENDERED AND RE-VERIFIED 2026-11-24 ~02:35–02:45 UTC — the
subtitle/title fix is in `render.py` (+ the overlap rule in
`layout.py`), EXP-005 and EXP-007 were re-rendered from the fixed
pipeline, determinism re-proven (A = B byte-identical), and full-res
intro + outro frames of both viewed: the collision is GONE in all
four frames. EXP-006 regression-checked byte-identical to its
recorded SHA — the fix leaves 2-line renders untouched. All three
videos are now verified clean; nothing published yet.**
**Purpose:** Day 3 (2026-11-24) needs 3 NEW videos for the 3/day ramp
(STATE.md Next step 4). These scripts are the creative bottleneck —
fact-checked questions, M3 design, M6 keyword routine — written now so
the 01:45 loop only has to render, verify and publish them as
EXP-005/006/007, spaced hours apart, one at a time, AI label ON.

## Deliverables (this directory)

| File | What it is | Planned experiment |
|---|---|---|
| `trivia-script.json` | Trivia round 3, 5 questions, 5 s think | EXP-005 |
| `riddle-script.json` | Riddle round 3, 3 riddles, 10 s think | EXP-006 |
| `trivia-school-script.json` | School-subjects trivia, 5 questions, 5 s think | EXP-007 |
| `trivia-quiz-round-3.mp4` | Rendered trivia r3, 97.23 s — **re-rendered 2026-11-24 ~02:35 UTC from the fixed pipeline; PASS (see §Fix applied + re-render)** | EXP-005 |
| `riddle-round-3.mp4` | Rendered riddle r3, 97.14 s — PASS (regression-checked byte-identical after the fix) | EXP-006 |
| `trivia-quiz-round-3-school.mp4` | Rendered school trivia, 95.08 s — **re-rendered 2026-11-24 ~02:37 UTC from the fixed pipeline; PASS (see §Fix applied + re-render)** | EXP-007 |
| `*-narration.wav`, `*-timings.json`, `*-words.json` | Narration, beat timings, Whisper word timestamps + WER | evidence |
| `segments/<id>/…` | Individual narration parts | evidence |
| `*-contact-sheet.jpg`, `*-frame-*.jpg` | Contact sheets + full-res reveal/hold frames (viewed) | evidence |
| `runB/*.mp4`, `*.sha256` | Determinism reruns + SHA256 records | evidence |
| `*-safezone.json` | Safe-zone checker results (0 failed frames each) | evidence |
| `synth.py`, `caption.py`, `render.py`, `layout.py`, `icons.py` | Build pipeline (prototype-2 copy; `render.py` carries the title auto-fit — see §Defect) | — |

All three use voice `af_heart`, 720×1280, 30 fps, the prototype-2
pipeline format (`beats` intro/ask/think/answer/outro, `hold_after: 1.5`
on every answer beat, `facts`/`riddles` + sources, `topic_phrase` +
`topic_source`, `caption`).

## Measured results — rendered and verified 2026-11-24 ~01:50–02:06 UTC; EXP-007 rebuilt and re-verified ~02:15–02:22 UTC; **EXP-005 and EXP-007 re-rendered from the fixed pipeline and re-verified ~02:35–02:45 UTC (see §Fix applied + re-render)**

Pipeline: copied verbatim from prototype-2 (`synth.py`, `caption.py`,
`layout.py`, `icons.py`) **except one adaptation in `render.py`** —
see §Defect below. Synth/caption ran under
`~/workspace/venv-inspection/bin/python` (kokoro-onnx +
faster-whisper, av 12.3.0); `render.py` ran under system `python3`
(Pillow 10.2.0 + numpy 1.26.4) because the venv has no Pillow and
`render.py` imports no `av` — it shells out to ffmpeg 8.1.2. This is
the same split round 2 must have used; nothing was installed or
upgraded.

### EXP-005 — Trivia round 3 (`trivia-quiz-round-3.mp4`) — RE-RENDERED FROM THE FIXED PIPELINE, PASS (2026-11-24 ~02:35 UTC; see §Fix applied + re-render)

- ffprobe: 720×1280, 30 fps, duration 97.230 s, 2917 frames written
  (ffprobe counts 2916 — same off-by-one as round 2), H.264 + AAC,
  3,697,603 bytes (was 3,697,523 in the defective build — the
  subtitle moved, so the file changed, as expected).
- SHA256 run A = run B =
  `b1b598d2ede7c9fb6297aee7c7d5d819403824d07b8938200f66afaf1bbb677b`
  — byte-identical (`cmp` confirms; see `trivia-quiz-round-3.sha256`).
  The defective build's SHA
  `5ffde933e2a8eb17e6f085fdb17092e41a89603d279ec9cd59df55d0f2fb438a`
  is **SUPERSEDED** — that render had the subtitle/title collision
  and must not be published.
- Narration: 97.23 s total, 183 words, synthesis 55.6 s (overall RTF
  0.57; per-part RTF 0.80–1.03). Mix peak 0.593, RMS 0.0513. Kokoro
  peak RSS 706 MB. (Unchanged — no re-synthesis; the re-render used
  the same narration/timings/words.)
- Captions: faster-whisper tiny.en, load 2.6 s, transcribe 4.3 s,
  language en p=1.00, **WER 0.022** (4 edits / 179 ref words),
  177 words timestamped, peak RSS 299 MB. All 4 edits are Whisper
  normalisations (e.g. "sixty" → "60", "two hundred seventy" → "270").
  (Unchanged — no caption re-run.)
- Render time: 67.7 s (run A), 65.7 s (run B).
- Safe-zone checker: **PASS — 2917 frames checked, 0 failed**
  (now including the new text-on-text overlap rule).
- blackdetect: 0 black segments. freezedetect: 0 frozen segments.
  silencedetect: 0 silence segments.
- Topic phrase: **survives verbatim** — intro words begin "This is a
  general knowledge quiz, five questions, …" (`general knowledge quiz`
  transcribed exactly). Status remains UNEVIDENCED in CSI.
- Contact sheet viewed (`trivia-contact-sheet-fixed.jpg`): title, legible
  questions, THINK! countdowns, green ANSWER banners, captions with
  the current word highlighted, progress bar. Full-res frames viewed:
  Q1 reveal (t=23.3), Q4 reveal (t=69.29), Q4 hold (t=73.28) — the
  Q4 answer PORTUGUESE is cleanly separated from its 2-line caption,
  and the hold shows the answer alone, no caption. No overlap in
  any answer beat. **Re-verification 2026-11-24 ~02:39 UTC (fixed
  build): full-res intro (t=5.0, `trivia-frame-intro-fixed.jpg`) —
  3-line subtitle "5 questions · One / catches almost / everyone"
  now sits entirely above GENERAL KNOWLEDGE QUIZ, "everyone" clear;
  full-res outro (t=93.0, `trivia-frame-outro-fixed.jpg`) — the
  orphan "4" now sits clear above YOUR SCORE?; caption "Did the
  Brazil question catch you?" clear below the title. Q4 reveal
  re-extracted (`trivia-frame-69.29-fixed.jpg`) and is byte-identical
  to the pre-fix frame — the fix touched only intro/outro. No
  overlap in any viewed frame.** The earlier "No overlap found"
  claim (02:06 UTC reading) covered only reveal/hold frames and was
  WRONG for intro/outro — that gap is recorded in §Defect below,
  not hidden.

### EXP-006 — Riddle round 3 (`riddle-round-3.mp4`) — PASS

- ffprobe: 720×1280, 30 fps, duration 97.135 s, 2915 frames written
  (ffprobe counts 2914), H.264 + AAC, 4,237,996 bytes.
- SHA256 run A = run B =
  `825aeb2913e2734c472b806720e8523ea2a7cc8f3978f797a62dd2a79fec02d2`
  — byte-identical (`cmp` confirms; see `riddle-round-3.sha256`).
- Narration: 97.14 s total, 200 words, synthesis 55.6 s (overall RTF
  0.57; per-part RTF 0.86–1.11). Mix peak 0.583, RMS 0.0498. Kokoro
  peak RSS 640 MB.
- Captions: faster-whisper tiny.en, load 2.2 s, transcribe 5.2 s,
  language en p=1.00, **WER 0.025** (5 edits / 197 ref words),
  197 words timestamped, peak RSS 304 MB. Edits are normalisations
  ("ten" → "10", "three" → "3" style digit forms).
- Render time: 76.0 s.
- Safe-zone checker: **PASS — 2915 frames checked, 0 failed**
  (first build; no rebuild needed).
- blackdetect: 0 black segments. freezedetect: 0 frozen segments.
  silencedetect: 0 silence segments.
- **Regression check after the subtitle/title fix (2026-11-24
  ~02:38 UTC): re-rendered once to a temp file
  (`/tmp/riddle-regression.mp4`, render 73.4 s, safe-zone 2915
  frames 0 failed) — SHA256
  `825aeb2913e2734c472b806720e8523ea2a7cc8f3978f797a62dd2a79fec02d2`,
  EXACTLY the recorded SHA; `cmp` confirms byte-identical to the
  published-candidate file. The fix leaves 2-line renders
  untouched. The good `riddle-round-3.mp4` was never overwritten;
  the temp file was left in /tmp.**
- Topic phrase: **survives verbatim** — intro words begin "These are
  riddles with answers, three riddles, 10 seconds each."
  Status remains UNEVIDENCED in CSI.
- Contact sheet viewed (`riddle-contact-sheet.jpg`): clues
  accumulating one by one, THINK! countdown (10 s), green ANSWER
  banners, captions present. Full-res frames viewed: R1 reveal
  (t=29.8), R1 hold (t=32.1), R3 reveal (t=88.9) — answers A CLOCK /
  A MIRROR cleanly separated from their 2-line captions; the hold
  shows the answer alone. No overlap found. **Confirmed
  2026-11-24 ~02:21 UTC:** full-res intro (t=5.0) and outro
  (t=94.0) frames viewed during the EXP-007 rebuild check — both
  clean, 2-line subtitles clear the title. EXP-006 is the only
  round-3 video unaffected by the subtitle/title defect.

### EXP-007 — School-subjects trivia (`trivia-quiz-round-3-school.mp4`) — RE-RENDERED FROM THE FIXED PIPELINE, PASS (2026-11-24 ~02:37 UTC; see §Fix applied + re-render)

**Rebuild reason (2026-11-24 ~02:15 UTC):** the script used British
"maths" (intro speak, intro subtitle, Q1 speak). The factory's M5
rules require American vocabulary for the US audience, so the script
was corrected to "math" everywhere — `grep -i maths` on
`trivia-school-script.json` now returns 0 matches. The previous
build (SHA
`b3d66c47a614331f3268ec0619266c97e0ec27439ff53421fae244db72a9a5f0`,
95.16 s) is **SUPERSEDED** — its MP4 and runB copy were overwritten
in place by the rebuild; the old SHA is recorded here only so the
superseded file can be recognised, and must not be published. The
stale frame `trivia-school-frame-86.0.jpg` (from the old build) was
deleted.

- ffprobe: 720×1280, 30 fps, duration 95.077 s, 2853 frames written
  (ffprobe counts 2852 — same off-by-one as round 2), H.264 + AAC,
  3,785,785 bytes (was 3,772,084 in the defective build — the
  subtitle moved, so the file changed, as expected).
- SHA256 run A = run B =
  `ce64ddfcc8a001c74728ad26a73d1e380172fbfda15c30e3b47c1d842d3e57b6`
  — byte-identical (`cmp` confirms;
  see `trivia-quiz-round-3-school.sha256`). The defective build's
  SHA
  `bb178cc0088bc5823066712cf35e74cd859f2660c935b8524adac8b95dd37189`
  is **SUPERSEDED** — that render had the subtitle/title collision
  and must not be published.
- Narration: 95.08 s total, 167 words, synthesis 54.1 s (overall RTF
  0.57; per-part RTF 0.78–1.24). Mix peak 0.525, RMS 0.0507. Kokoro
  peak RSS 687 MB. The corrected "math" is audible in the new
  narration — Whisper transcribed "from math" in the intro and Q1.
  (Unchanged by the re-render — same narration/timings/words.)
- Captions: faster-whisper tiny.en, load 2.4 s, transcribe 4.6 s,
  language en p=1.00, **WER 0.055** (9 edits / 165 ref words),
  161 words timestamped, peak RSS 299 MB — identical WER to the
  superseded build. All 9 edits are Whisper normalisations, none
  is a misheard word: "subjects" → "subject's" (possessive),
  "fifty six" → "56" (twice), "four thousand one hundred" →
  "4,100". (Unchanged — no caption re-run.)
- Render time: 65.6 s (run A), 66.2 s (run B).
- Safe-zone checker: **PASS — 2853 frames checked, 0 failed**
  (now including the new text-on-text overlap rule).
- blackdetect: 0 black segments. freezedetect: 0 frozen segments.
  silencedetect: 0 silence segments.
- Topic phrase: **PARTIAL — same finding as the superseded build.**
  Spoken: "This is a school subjects quiz — …". Whisper
  transcribed the intro as "This is a school subject's quiz …" —
  the three words are present in order, but "subjects" came out as
  the possessive "subject's" (a homophone; "subjects" and
  "subject's" sound identical, so no rewording fixes this except
  dropping the word, which would break the phrase). The on-screen
  intro title shows SCHOOL SUBJECTS QUIZ correctly, so a viewer is
  never misled; TikTok's auto-caption/SEO text would read
  "subject's". The script was NOT reworded. Status remains
  UNEVIDENCED in CSI.
- Contact sheet viewed (`trivia-school-contact-sheet-fixed.jpg`):
  title SCHOOL SUBJECTS QUIZ fits, all five answers legible (56,
  CARBON DIOXIDE, GEORGE WASHINGTON, CANBERRA, THE NILE). Full-res
  frames viewed: Q4 reveal (t=68.5), Q4 hold (t=72.0), Q5 reveal
  (t=85.0) — CANBERRA / THE NILE cleanly separated from their
  captions; the hold shows the answer alone. No overlap in any
  answer beat.
- **Re-verification 2026-11-24 ~02:40 UTC (fixed build): full-res
  intro (t=5.0, `trivia-school-frame-intro-fixed.jpg`) — 3-line
  subtitle "5 questions · Math, / science, history, / geography"
  now sits entirely above SCHOOL SUBJECTS QUIZ, "geography" clear;
  full-res outro (t=92.0, `trivia-school-frame-outro-fixed.jpg`) —
  "next round" now sits clear above YOUR SCORE?; caption "Did the
  capital question catch you?" clear below the title. Q4 reveal
  re-extracted (`trivia-school-frame-68.5-fixed.jpg`) and is
  byte-identical to the pre-fix frame — the fix touched only
  intro/outro. No overlap in any viewed frame.**
- **Historical visual check FAIL (defective build, 2026-11-24
  ~02:20 UTC, see §Defect below):** full-res intro frame (t=5.0,
  also t=9.5 — persistent, not animation): the subtitle's third
  line "geography" was struck through by the title SCHOOL.
  Full-res outro frame (t=92.0): the subtitle's third line "next
  round" was struck through by the title YOUR. Frames kept as
  evidence: `trivia-school-frame-5.0.jpg`,
  `trivia-school-frame-92.0.jpg`. The automated safe-zone checker
  (then without an overlap rule) could not catch this — both boxes
  sat inside the safe box; only their overlap was wrong. That
  defect is fixed and re-verified above; the defective SHA is
  SUPERSEDED.

## Defect found and fixed — intro title overflowed the safe box (trivia)

**First trivia build: safe-zone FAIL, 293/2917 frames failed.**
Every recorded violation was the intro `title` box, frames 8–27
onward (the JSON keeps the first 20; 293 failed frames ≈ the whole
~10 s intro): box x 73–526, y 430–647 — left edge 73 < 80, and
x1 526 > 520 below y=560 (right-column rule).

Root cause (measured, not guessed): the intro title is the M6 topic
phrase `GENERAL KNOWLEDGE QUIZ` at F_TITLE (DejaVu Sans Bold 64 pt).
`_title_image` wraps at CONTENT_MAX_W 440 px but cannot split a
single word, and **KNOWLEDGE alone is 462 px wide** at that size —
wider than the whole 440 px column. Centred on x=300 it spans
69–531, outside the safe box on both sides. Round 2 titles
("TRIVIA ROUND 2", "RIDDLE ROUND 2") had no word wider than 440 px,
so the gap never fired. The other two round-3 titles fit
("RIDDLES WITH ANSWERS": widest word ANSWERS 359 px; "SCHOOL
SUBJECTS QUIZ": widest SUBJECTS 351 px) — only trivia broke.

Fix (pipeline, at the root for this format class): `_title_image`
in `render.py` now auto-fits — it shrinks the title font (64 pt down
in 2 pt steps, floor 36 pt, line height scaled with the font) until
the widest wrapped line fits CONTENT_MAX_W. "GENERAL KNOWLEDGE QUIZ"
now renders at 60 pt, 424 px wide (box x 88–512, inside the safe
box); "YOUR SCORE?" and the other titles are unchanged at 64 pt.
The trivia video was rebuilt from scratch (new narration was NOT
needed — the defect was visual only — but the render was redone in
full; the first build's MP4 was deleted and its SHA was never
recorded, so no first-build SHA exists to quote). The fix was
verified by the checker (2917 frames, 0 failed) and by viewing the
intro on the contact sheet: the three-line title sits inside the
safe area and is legible.

Why not a content fix (shortening the title)? Any title containing
KNOWLEDGE breaks at 64 pt, so shortening would have meant dropping
the M6 topic phrase from the title — weakening the experiment design
recorded in this report (phrase in speak + title + caption). The
auto-fit keeps all three placements and fixes the class for every
future long-word title. The alternative was considered and rejected
for that reason; it is recorded here, not hidden.

**Pipeline note:** `render.py` in this directory is therefore NOT a
verbatim copy of prototype-2's any more — it carries the one
auto-fit change above. `synth.py`, `caption.py`, `layout.py`,
`icons.py` are verbatim copies. The auto-fit should be carried
forward to the next prototype's pipeline (and noted for
`factory/DESIGN_RULES.md` if the loop run wants it there — this
task does not edit factory files).

## Defect found on re-viewing — intro/outro subtitle collides with the title (EXP-007, and EXP-005 too)

**Found 2026-11-24 ~02:20 UTC by viewing full-res frames of the
rebuilt EXP-007** (the task required checking for text-on-text
overlap, which the automated checker cannot catch). It is NOT a
regression from the maths→math rebuild: the layout is identical in
both builds, and the same collision was then confirmed in EXP-005's
already-rendered video. The earlier "No overlap found" notes in this
report are therefore WRONG for intro/outro frames — the earlier
visual checks only viewed reveal/hold frames and contact-sheet
thumbnails (too small to see the collision), never a full-res
intro/outro frame. That gap is recorded here, not hidden.

What happens, frame by frame (all verified by viewing full-res
frames, not by guessing from code):

| Video | Beat | Subtitle lines | Collision |
|---|---|---|---|
| EXP-007 (this rebuild) | intro | 3 ("5 questions · Math, / science, history, / geography") | "geography" struck through by SCHOOL — frames t=5.0 and t=9.5 (persistent, not animation) |
| EXP-007 (this rebuild) | outro | 3 ("Comment your score / below · Follow for the / next round") | "next round" struck through by YOUR — frame t=92.0 |
| EXP-005 | intro | 3 ("5 questions · One / catches almost / everyone") | "everyone" struck through by GENERAL — frame t=5.0 |
| EXP-005 | outro | 2 + orphan "4" ("Comment your score / below · Follow for round / 4") | the orphan "4" sits inside YOUR — frame t=93.0 |
| EXP-006 | intro | 2 ("3 riddles · Pause and try / each one") | none — frame t=5.0 clean |
| EXP-006 | outro | 2 ("Comment your score · / Follow for round 4") | none — frame t=94.0 clean |

Root cause (read from `render.py` `frame_for`, intro/outro
branches): the subtitle is drawn from y=310 with 50 px line height,
while the title image is pasted with its top fixed at y=430 no
matter how many subtitle lines there are. A 2-line subtitle ends
around y=410 and clears the title; a 3-line subtitle spans
~310–460 and its last line lands on top of the title. The
safe-zone checker records both boxes and only tests that each sits
inside the safe box — overlap between two in-bounds boxes is
invisible to it, which is why it passed 2853/2853 frames.

Why the earlier title auto-fit did not prevent this: it only
shrinks the title font so the title fits horizontally; it does not
move the title down when the subtitle grows. The two defects are
the same class (fixed title geometry vs variable text) at different
axes.

Fix direction (NOT implemented here — this task was rebuild +
verify + report; the fix touches the shared pipeline and forces
re-renders of EXP-005 and EXP-007): compute the title's top from
the wrapped subtitle's line count (e.g. title_top = 310 +
50 × n_lines + gap), or cap intro/outro subtitles at 2 lines, or
both. Whichever is chosen, it is a pipeline rule, not a one-video
patch — it must be verified by viewing a full-res intro AND outro
frame of every affected video, and the safe-zone checker should
gain an overlap test between recorded text boxes so this class
cannot pass silently again. Until then: **EXP-005 and EXP-007 must
not be published; EXP-006 is unaffected.**

## Fix applied + re-render and re-verification — subtitle/title collision (2026-11-24 ~02:31–02:45 UTC)

**The fix (pipeline, in this directory — parent loop run, not this
task):** `render.py` gained `_subtitle_lines` (shrinks the subtitle
font until the subtitle wraps to ≤3 lines) and `_subtitle_top`
(bottom-anchors the subtitle block above the title:
`min(310, 430 - n_lines*lh - 16)`), with TITLE_TOP = 430 kept
constant; the intro/outro call sites were updated. `layout.py`
`check_boxes` gained a text-on-text overlap rule (subtitle∩title,
caption∩title, caption∩answer) — unit-tested, and clean layouts
pass. The rule is now part of every render's safe-zone check, so
this class cannot pass silently again.

**Re-render (this task, system `python3`, ffmpeg 8.1.2; no
synth/caption re-runs — narration, timings and words unchanged):**

| Video | Run A SHA256 | Run B SHA256 | A = B? | Render A / B | Duration | Size |
|---|---|---|---|---|---|---|
| EXP-005 trivia r3 | `b1b598d2…` (full: `b1b598d2ede7c9fb6297aee7c7d5d819403824d07b8938200f66afaf1bbb677b`) | same | yes (`cmp`) | 67.7 s / 65.7 s | 97.230 s | 3,697,603 B |
| EXP-007 school r3 | `ce64ddfc…` (full: `ce64ddfcc8a001c74728ad26a73d1e380172fbfda15c30e3b47c1d842d3e57b6`) | same | yes (`cmp`) | 65.6 s / 66.2 s | 95.077 s | 3,785,785 B |

**Verification of the fixed builds (measured, this task):**

| Check | EXP-005 | EXP-007 |
|---|---|---|
| ffprobe | 720×1280, 30 fps, 97.230 s, 2916 frames counted (2917 written), H.264 + AAC | 720×1280, 30 fps, 95.077 s, 2852 frames counted (2853 written), H.264 + AAC |
| Safe-zone (incl. new overlap rule) | 2917 frames checked, **0 failed** | 2853 frames checked, **0 failed** |
| blackdetect | 0 segments | 0 segments |
| freezedetect | 0 segments | 0 segments |
| silencedetect | 0 segments | 0 segments |
| Intro frame t=5.0 viewed full-res | `trivia-frame-intro-fixed.jpg` — "everyone" clear above GENERAL KNOWLEDGE QUIZ; caption clear below title | `trivia-school-frame-intro-fixed.jpg` — "geography" clear above SCHOOL SUBJECTS QUIZ; caption clear below title |
| Outro frame viewed full-res | t=93.0 `trivia-frame-outro-fixed.jpg` — orphan "4" clear above YOUR SCORE?; caption clear below title | t=92.0 `trivia-school-frame-outro-fixed.jpg` — "next round" clear above YOUR SCORE?; caption clear below title |
| Reveal frame re-viewed | Q4 t=69.29 `trivia-frame-69.29-fixed.jpg` — PORTUGUESE clean, byte-identical to pre-fix frame | Q4 t=68.5 `trivia-school-frame-68.5-fixed.jpg` — CANBERRA clean, byte-identical to pre-fix frame |
| Contact sheet | `trivia-contact-sheet-fixed.jpg` (720×960, 12 frames) viewed — intro and outro tiles clean | `trivia-school-contact-sheet-fixed.jpg` (720×960, 12 frames) viewed |

**Verdict: PASS for both videos.** The collision is gone in all
four intro/outro frames, the captions stay clear of the titles,
the overlap rule now guards every frame, and determinism holds
(A = B byte-identical on both).

**Regression check — EXP-006 (2026-11-24 ~02:38 UTC):**
re-rendered once to a temp file (`/tmp/riddle-regression.mp4`,
73.4 s, safe-zone 2915 frames 0 failed) — SHA256 exactly the
recorded
`825aeb2913e2734c472b806720e8523ea2a7cc8f3978f797a62dd2a79fec02d2`
(`cmp` byte-identical). The fix leaves 2-line renders untouched.
The good `riddle-round-3.mp4` was never overwritten.

**Superseded SHAs (defective renders — must not be published):**
EXP-005 `5ffde933e2a8eb17e6f085fdb17092e41a89603d279ec9cd59df55d0f2fb438a`;
EXP-007 `bb178cc0088bc5823066712cf35e74cd859f2660c935b8524adac8b95dd37189`
(and the earlier maths build `b3d66c47…`, already superseded
above). The defective MP4s were overwritten in place by the fixed
re-renders; the old SHAs are recorded here only so a stray copy
can be recognised.

**One cosmetic observation, not a defect:** at thumbnail scale the
intro star icon looked tight against the "5" of "5 questions". A
3× zoomed crop of both intro frames shows a clear gap — the star
does not touch the "5" in either video. No action needed.

**Lesson carried forward:** the checker alone cannot be trusted
for overlap — every future video needs a full-res intro AND outro
frame viewed, not just reveal/hold frames. That is now part of
the verification routine for this prototype, and the overlap rule
in `layout.py` is the automated backstop.

## The third video — why school subjects, not facts

STATE.md step 4 leaves the third video open ("trivia r3 + riddle r3 +
a third video"). This run chose a **themed trivia round** (school
subjects: maths, science, history, geography) because:

1. It tests seed-queue phrase #2 (`school subjects quiz`,
   DOCUMENTED-OBSERVED) against #1's mixed general-knowledge round —
   themed vs mixed is a real variable, using the same proven trivia
   pipeline, no new format code.
2. The did-you-know facts format (second wave in the niche decision)
   has no render format yet — building it is a separate format-design
   task, not a script copy. It is NOT tested by this round, and this
   report does not claim otherwise.

## M6 keyword routine (§11) — applied

| Video | Topic phrase | Queue | Evidence | Where it appears |
|---|---|---|---|---|
| EXP-005 trivia r3 | `general knowledge quiz` | §12 #1 | DOCUMENTED-OBSERVED (M5 Video B caption) — **CSI check NOT yet run, so UNEVIDENCED in CSI** | Intro speak (first sentence), intro title `GENERAL KNOWLEDGE QUIZ`, caption first line |
| EXP-006 riddle r3 | `riddles with answers` | §12 #7 | UNEVIDENCED — CSI check NOT yet run | Intro speak, intro title `RIDDLES WITH ANSWERS`, caption first line |
| EXP-007 school subjects | `school subjects quiz` | §12 #2 | DOCUMENTED-OBSERVED (M5 Video A, @quizempire5) — **CSI check NOT yet run, so UNEVIDENCED in CSI** | Intro speak, intro title `SCHOOL SUBJECTS QUIZ`, caption first line |

No phrase is described as a verified CSI content gap anywhere in
these scripts — the factory has still not opened CSI (§5.7). The
first CSI read remains an open task; it can promote or drop these
phrases before the next round, and the experiment-log entries must
record the phrases as UNEVIDENCED in CSI.

Captions (in each script JSON, `caption` field, to be typed verbatim
at upload): 171–198 characters, phrase first, one score prompt,
5 hashtags each (M6 cap).

## The scripts

### EXP-005 — Trivia round 3 (general knowledge quiz)

Hook: HOOKS.md #5, The Common Mistake (intro promises one question
catches almost everyone; Q4 delivers it).

- Q1 (easy opener): fastest land animal → **the cheetah** (~60 mph).
- Q2: which mammal can fly → **a bat** (only mammal with true flight).
- Q3: closest planet to the Sun → **Mercury** (88-day orbit).
- Q4 (common-mistake slot): main language of Brazil → **Portuguese**,
  not Spanish.
- Q5 (hardest last): bones in an adult human → **206**.
- Outro: score recap + comment ask + follow for round 4.

### EXP-006 — Riddle round 3 (riddles with answers)

Hook: HOOKS.md #8, The Personal Dare (pause and try each one).
All three riddles are original wording; answers are everyday objects;
no answer repeats rounds 1–2 (echo, shadow, towel, bookmark,
traffic light, pencil).

- R1: **a clock** — hands that never clap, a face that never smiles.
- R2: **a key** — opens doors, teeth that never bite, lose it and
  you are locked out.
- R3: **a mirror** — shows your face, copies you backwards.

### EXP-007 — School-subjects trivia

One subject per question, difficulty rising, common-mistake slot at Q4.

- Q1 (math, easy — corrected from "maths" in the 2026-11-24 ~02:15
  UTC rebuild; see §Measured results): 7 × 8 → **56**.
- Q2 (science): gas plants take in → **carbon dioxide**.
- Q3 (history): first US president → **George Washington** (1789–1797).
- Q4 (geography, common-mistake slot): capital of Australia →
  **Canberra**, not Sydney.
- Q5 (geography, hardest): longest river → **the Nile** (~4,100 miles).

## Fact-checking (every trivia answer verified before rendering)

| Question | Answer | Source |
|---|---|---|
| Fastest land animal? | Cheetah, ~60 mph in short bursts | Merriam-Webster, "cheetahs" — https://www.merriam-webster.com/dictionary/cheetahs |
| Which mammal can fly? | Bat — only mammal capable of true, sustained powered flight | WildE Planet, "Wild Animal Facts" — https://wildeplanet.com/animals/animal-facts/ |
| Closest planet to the Sun? | Mercury — orbits in only 88 Earth days | NASA Goddard, "Solar System Tour — Mercury" — http://science.gsfc.nasa.gov/690/solar-system-tour/Mercury.html |
| Main language of Brazil? | Portuguese — official language; Spanish is the neighbours' language | Britannica, "Brazil Facts" — https://mendel-preview.dev-ext.britannica.com/facts/Brazil |
| Bones in an adult? | 206 (commonly counted) | Cleveland Clinic, "Bones: How Many Do Humans Have" — https://my.clevelandclinic.org/health/articles/25176-bones |
| 7 × 8? | 56 | Arithmetic |
| Gas plants take in? | Carbon dioxide | Standard school science (photosynthesis) |
| First US president? | George Washington, 1789–1797 | Britannica — https://www.britannica.com/biography/George-Washington |
| Capital of Australia? | Canberra — chosen 1908; Sydney is the largest city | National Capital Authority — https://www.nca.gov.au/canberra-seat-government |
| Longest river? | The Nile, ~6,650 km (4,132 miles) | Britannica, "World's largest rivers" — https://mendel-preview.dev-ext.britannica.com/science/river/Distribution-of-rivers-in-nature |

**Two honest caveats, recorded in the scripts' `facts` fields:**
- **Bones:** Cleveland Clinic says adults have *between 206 and 213*
  bones; 206 is the commonly quoted count. The spoken reveal says
  "Two hundred six" — the standard quiz answer — and the `explain`
  field gives the baby figure (about 270) rather than claiming an
  exact universal count.
- **Nile:** the Nile-vs-Amazon length is disputed by measurement
  method (Guinness/Britannica credit the Nile; some 2007–08 claims
  put the Amazon longer). The script says the Nile "is credited as
  the longest" in the `explain` field and notes the Amazon carries
  far more water — it does not present a disputed measurement as
  settled fact.

No question or riddle answer repeats rounds 1–2 (checked by script
against all four earlier script JSONs).

## M3 / DESIGN_RULES compliance (checked by script, 2026-11-23 ~20:30 UTC)

- Every answer beat carries `hold_after: 1.5`; score recap and CTA
  only in the outro; each ask opens with a gap-creating lead, not a
  bare number.
- Foothold + guess test on every question; difficulty rises
  (easy opener → hardest last); one common-mistake question per
  trivia round (Brazil Q4, Canberra Q4).
- **Reveal spoken text ≤67 characters in all 13 reveals** (limit:
  ≤4 caption lines, ~75 characters comfortable per Rule 3) — the
  Q4-overwrite defect class from round 2 cannot recur from length
  alone. Longer facts live in `explain`, not in the spoken reveal.
- Captions 171–198 characters, 5 hashtags each, phrase first.
- American spelling/vocabulary throughout; US customary units
  (miles, not km, in spoken reveals); no unmeasured pass-rate claim
  ("only geniuses", "only 1%") anywhere.

Validation run: all three JSONs parse; all reveals ≤80 chars;
all captions 150–300 chars with ≤5 hashtags; no repeated
question/answer vs rounds 1–2. (`python3` check, this run.)

## What remains (for the 01:45 loop — NOT done here)

1. ~~Copy the prototype-2 pipeline …~~ **DONE 2026-11-24 ~01:50–02:06
   UTC** (this task): pipeline copied; one adaptation in `render.py`
   (title auto-fit — see §Defect above).
2. ~~Synthesise narration …, render, and verify each video …~~
   **CORRECTED 2026-11-24 ~02:22 UTC:** automated checks pass on
   all three, but full-res viewing found a subtitle/title overlap
   in the intro/outro of EXP-005 and of the rebuilt EXP-007 (see
   §Defect above). EXP-006 is clean. **Do not treat "all three
   PASS" as current — it was the 02:06 UTC reading and is now
   superseded.**
3. ~~Check the topic phrase survives Whisper transcription in each
   intro …~~ **DONE:** trivia verbatim ✓, riddle verbatim ✓, school
   PARTIAL — "school subject's quiz" (possessive normalisation;
   finding recorded above, script not reworded). Re-confirmed on
   the rebuilt school video's new narration.
4. **UNBLOCKED 2026-11-24 ~02:45 UTC:** the subtitle/title defect
   is fixed in `render.py` (+ overlap rule in `layout.py`),
   EXP-005 and EXP-007 are re-rendered and re-verified (see §Fix
   applied + re-render), and EXP-006 is regression-checked
   byte-identical. Publish as EXP-005/006/007 spaced hours apart
   on 2026-11-24, one at a time, AI label ON before every post,
   using the fixed publish script under `xvfb-run -a` with
   venv-playwright + `PLAYWRIGHT_BROWSERS_PATH`; record each video
   ID, caption and phrase (with its UNEVIDENCED-in-CSI status) in
   `factory/EXPERIMENT_LOG.md`; measure 2026-12-01 (7-day window,
   needs ≥1,000 views). **Publish only the NEW SHAs:**
   EXP-005 `b1b598d2…`, EXP-007 `ce64ddfc…`; the superseded SHAs
   (`5ffde933…`, `bb178cc0…`) must not be published. EXP-006
   publishes its unchanged `825aeb29…` build.
5. Update STATE.md / RUNLOG.md from the loop run. Do NOT push to
   GitHub from the loop (Mohamed's rule: pushes only from the main
   chat while he is present — these three new files join the
   pending-push list).

## What this does NOT prove

- That the M6 phrases carry search demand — none has a CSI reading
  yet. That is the next evidence step, not a claim in this report.
- That themed trivia beats mixed trivia, or that these rounds will
  perform — only the 7-day Studio windows (judged 2026-12-01) can
  say that.
- That the voice sounds natural or American — `af_heart` is judged
  by audience data, per the ownership rule.
