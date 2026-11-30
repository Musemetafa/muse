# Prototype 6 — Day-6 round-6 production (2026-11-26 ~19:47–20:25 UTC)

**Status: ALL THREE VIDEOS RENDERED AND VERIFIED PASS (explainer as a regression build).**
**Purpose:** Day 6 (2026-11-27) needs 3 NEW videos for the 3/day ramp
(STATE.md Next step 18). EXP-014 publishes at the 01:45 run, EXP-015
at the 07:45 run, EXP-016 at the 13:45 run, spaced hours apart, one
at a time, AI label ON. Nothing published in this run; no push to
GitHub from this run.

## Deliverables (this directory)

| File | What it is | Planned experiment |
|---|---|---|
| `trivia-script.json` | Trivia round 6, general knowledge, 5 questions, 5 s think | EXP-014 |
| `riddle-script.json` | Riddle round 6, 3 everyday-object riddles, 10 s think | EXP-015 |
| `explainer-script.json` | Explainer debut: "Why is the sky blue?", 3 steps, no think beats | EXP-016 |
| `trivia-quiz-round-6.mp4` | Rendered trivia round 6, 97.87 s — **PASS** | EXP-014 |
| `riddle-round-6.mp4` | Rendered riddle round 6, 92.26 s — **PASS** | EXP-015 |
| `explainer-sky-blue.mp4` | Rendered explainer, 82.22 s — **PASS (regression build)** | EXP-016 |
| `FACTCHECK.md` | Per-item fact-check note with source URLs | evidence |
| `*-narration.wav`, `*-timings.json`, `*-words.json` | Narration, beat timings, Whisper word timestamps + WER | evidence |
| `segments/<id>/…` | Individual narration parts | evidence |
| `evidence/<id>/…` | Per-video evidence subdirs: contact sheets + full-res intro/outro/reveal/hold/think/frame-0 frames (viewed) | evidence |
| `regression-final/*.mp4` | Regression renders of trivia + riddle against the FINAL pipeline (byte-identical to finals) | evidence |
| `runB-trivia/`, `runB-riddle/`, `runB-explainer/` | Determinism reruns + SHA256 records | evidence |
| `*-safezone.json` | Safe-zone checker results (0 failed frames each) | evidence |
| `synth.py`, `caption.py`, `render.py`, `layout.py`, `icons.py` | Build pipeline (prototype-5 copy + explainer step branch + 2 fixes — see §Defects) | — |

All three use voice `af_heart`, 720×1280, 30 fps, the prototype-5
pipeline format (`beats` intro/ask/think/answer/outro, `hold_after:
1.5` on every answer beat; the explainer uses the new `step` beat
kind with `hold_after: 1.5` per step), `facts`/`riddles`/`steps` +
sources, `topic_phrase` + `topic_source`, `caption`).

## Slate decision — what this round tests

Round 5 tested hook variants on all three proven formats (trivia
#3, riddles #5, facts #1). Round 6 varies one thing per video,
each a clean single-variable test against its round-5 (or round-4)
control:

1. **EXP-014 — trivia round 6, general knowledge.** Hook #8 The
   Personal Dare (new pattern for trivia): "Pause the video on
   each one, and try it before I reveal the answer." Control:
   EXP-011 (trivia round 5). Variable: hook (#8 vs #3 on EXP-011).
2. **EXP-015 — riddle round 6, everyday objects.** Hook #1 The
   Direct Question, adapted (new pattern for riddles): "Three
   riddles. Can you solve all three before the answers?" No
   pass-rate claim anywhere (M5 rule 7). Control: EXP-012 (riddle
   round 5). Variable: hook (#1 vs #5 on EXP-012).
3. **EXP-016 — explainer debut, "Why is the sky blue?"**
   Format debut: three explanation steps, no questions, no think
   beats, no score — the second-wave format round 5 deferred to
   round 6. Hook #1 The Direct Question, adapted: the video opens
   with the question it answers. Control: EXP-008 (facts round 1).
   Variable: format (explainer vs true/false facts).

**Third-format decision (coordinator's, from the evidence): the
explainer debut, NOT facts round 3.** Reasons: (1) the facts format
now has two data points (EXP-008, EXP-013) and a third facts video
would add little while EXP-008/EXP-013 are still unjudged (judged
2026-12-02/03); the explainer is the remaining untested second-wave
format and one video is exactly what a debut needs. (2) It IS
buildable to the same quality bar this run — judged from the code,
not assumed: `synth.py` is fully generic over beat kinds (only
`think` is special-cased; every other kind synthesizes its `speak`
parts and `hold_after` is handled generically) and `caption.py`
transcribes the whole WAV regardless of beats, so neither needed
any change; only `render.py` needed one additive branch (~20 lines
reusing the ask-branch headline fit + the caption band) plus one
word in the caption-kind list, with no existing branch touched.
(3) It is a clean single-variable test vs EXP-008 (format only:
explainer vs true/false facts). What this choice tests that a third
facts round would not: whether a non-quiz explanation format can
hold a viewer for 60+ seconds with no score and no countdown.

## Measured results — rendered and verified 2026-11-26 ~19:57–20:25 UTC

Pipeline: copied verbatim from prototype-5 (`synth.py`,
`caption.py`, `layout.py`, `icons.py`) **plus the new `step` beat
branch in `render.py`** — see §Defects below. The pipeline was
FROZEN before the parallel renders (SHAs recorded at freeze:
render.py `ef18c796…`, layout.py `3f888093…`, synth.py `2ee1658c…`,
caption.py `a34ec569…`, icons.py `664da9f9…`). Synth/caption ran
under `~/workspace/venv-inspection/bin/python` (kokoro-onnx +
faster-whisper, av 12.3.0); `render.py` ran under system `python3`
(Pillow + numpy) and shells out to ffmpeg 8.1.2. Nothing was
installed or upgraded.

The trivia and riddle finals below are FIRST-pass builds. The
explainer final is a REGRESSION build (see §Defects 1–2): its
first pass failed on a real caption×headline overlap the checker
could not see, the pipeline was fixed centrally, and all three
videos were re-rendered against the FINAL pipeline — trivia and
riddle came back byte-identical, the explainer came back fixed.

### EXP-014 — Trivia round 6 (`trivia-quiz-round-6.mp4`) — PASS

- ffprobe: 720×1280, 30 fps, duration 97.87 s (video 97.867 s),
  2937 frames written (ffprobe counts 2936 — same off-by-one as
  rounds 2–5), H.264 + AAC, 3,726,905 bytes.
- SHA256 run A = run B =
  `63e755c572428621cd441842c71b044f545db08d043f4381977353a0af426ace`
  — byte-identical (`cmp` confirms). Verified independently by the
  coordinator (sha256sum of final + runB copy). Regression render
  against the FINAL pipeline (after the explainer fix) is also
  byte-identical — see §Regression checks.
- Narration: 97.90 s total, 192 words, synthesis 196.9 s (RTF
  2.01). Mix peak 0.503, RMS 0.051.
- Captions: faster-whisper tiny.en, language en p=1.00, **WER
  0.016** (3 edits / 187 ref words), 186 words timestamped.
  One visible Whisper artifact: "Lake Backel" for "Baikal" in the
  transcript — on-screen text comes from script text, never
  Whisper, and the viewed frame confirms "LAKE BAIKAL".
- Render time: 198.4 s; regression render 209.5 s.
- Safe-zone checker: **PASS — 2937 frames checked, 0 failed**
  (including the overlap rule).
- blackdetect: 0 black segments. freezedetect: 0 frozen segments.
  silencedetect: 0 silence segments.
- Topic phrase: **present** — intro transcription: "This is a
  general knowledge quiz…" Status remains UNEVIDENCED in CSI.
- Full-res frames viewed: **literal frame 0** — title "GENERAL
  KNOWLEDGE QUIZ" at full scale/opacity from t=0 (title-zone
  bright fraction 0.1344); **frame 0 at 180×320 tile size** —
  title reads clearly, sits in the middle third (Rule 5 cover
  check PASS); intro (t=2.0); ask-1 (t=10.0); think-1 (t=16.0,
  "THINK!" + 3); reveal-1 (t=20.0, JUPITER); hold-1 (t=22.8);
  ask-3 (t=42.0); reveal-3 (t=53.0, WASHINGTON, D.C.);
  ask-5 (t=77.0); outro (t=95.0, "YOUR SCORE?"). Contact sheet
  (12 frames) clean — all five answers legible (JUPITER, THE
  ARCTIC OCEAN, WASHINGTON, D.C., LAKE BAIKAL, VENUS).

### EXP-015 — Riddle round 6 (`riddle-round-6.mp4`) — PASS

- ffprobe: 720×1280, 30 fps, duration 92.26 s (video stream
  92.233 s), 2768 frames written (ffprobe counts 2767 — same
  off-by-one), H.264 + AAC, 4,180,488 bytes.
- SHA256 run A = run B =
  `251199c9648fa48dd4523f6a1848d261f76e1c43ecdf42ae36882b2f9a6cddf1`
  — byte-identical (`cmp` confirms). Verified independently by the
  coordinator. Regression render against the FINAL pipeline
  (after the explainer fix) is also byte-identical — see
  §Regression checks.
- Narration: 92.25 s total, 185 words, synthesis 194.4 s (RTF
  2.11). Mix peak 0.522, RMS 0.0491.
- Captions: faster-whisper tiny.en, language en p=1.00, **WER
  0.016** (3 edits / 183 ref words), 183 words timestamped.
- Render time: ~200 s (not separately logged); regression render
  223.5 s.
- Safe-zone checker: **PASS — 2768 frames checked, 0 failed**
  (including the overlap rule).
- blackdetect: 0 black segments. freezedetect: 0 frozen segments.
  silencedetect: 0 silence segments (no think-beat silence flag
  to explain away).
- Topic phrase: **survives verbatim** — intro words "riddles
  with answers" at the start of the transcript. Status remains
  UNEVIDENCED in CSI.
- Full-res frames viewed: **literal frame 0** — title "RIDDLES
  WITH ANSWERS" at full scale/opacity (title-zone bright fraction
  0.1332, zone mean luminance 75.1); **frame 0 at 180×320 tile
  size** — title reads clearly (Rule 5 cover check PASS); intro
  (t=2.0); ask-1 clue-2 (t=11.0); think-1 (t=22.0, "THINK!" + 6);
  reveal-1 (t=29.0, A WALLET); ask-2 clue-1 (t=35.0); reveal-2
  (t=56.0, A PILLOW); ask-3 clue-1 (t=61.0) and clue-3 (t=70.0);
  think-3 (t=78.0); reveal-3 (t=84.5, A LADDER); hold-3 (t=87.0);
  outro (t=90.5, "HOW MANY DID YOU SOLVE?"). Contact sheet
  (12 frames) clean.

### EXP-016 — Explainer debut (`explainer-sky-blue.mp4`) — PASS (regression build)

- ffprobe: 720×1280, 30 fps, duration 82.22 s (video stream
  82.200 s), 2467 frames written (ffprobe counts 2466 — same
  off-by-one), H.264 + AAC, 4,647,848 bytes.
- SHA256 run A = run B =
  `6948bf607d391f5a9fcb84b92ef7c6b7d013ab1f2cb914e72dd641f031d4765a`
  — byte-identical (`cmp` confirms). Verified independently by the
  coordinator. **This is the REGRESSION build** (see §Regression
  checks): the first-pass SHA
  `06c7fee92b54c5d4aaeff77a7ec311b9aabac474bb74db7dfdd86deeadbd3023`
  (4,559,397 bytes) is **SUPERSEDED** — it failed on caption×
  headline overlap (502/2467 frames) and must NOT be published.
- Narration: 82.22 s total, 249 words, synthesis 200.2 s (RTF
  2.44). Mix peak 0.473, RMS 0.0588. No think beats; the 1.5 s
  step holds carry only the quiet bed and are NOT flagged as
  silence.
- Captions: faster-whisper tiny.en, language en p=1.00, **WER
  0.000** (0 edits / 244 ref words), 244 words timestamped.
- Render time (regression build): 206.0 s; second determinism
  render 71.4 s.
- Safe-zone checker: **PASS — 2467 frames checked, 0 failed**
  (including the NEW caption×headline overlap pair).
- blackdetect: 0 black segments. freezedetect: 0 frozen segments.
  silencedetect: 0 silence segments.
- Topic phrase: **present** — transcript opens "Why is the sky
  blue? The answer is simpler than you think…" Status remains
  UNEVIDENCED in CSI.
- Full-res frames viewed: **literal frame 0** — title "WHY IS THE
  SKY BLUE" at full scale/opacity (title-zone bright fraction
  0.105 on the first pass, band y 430–650; 0.0721 on the
  regression build, band y 380–700 — different bands, both
  clearly non-zero, and the title was viewed legible in both);
  **frame 0 at 180×320 tile size** — title reads clearly in the
  middle third (Rule 5 cover check PASS); intro (t=2.0); Step 1
  mid (t=15.0) and hold (t=20.0/26.0); **Step 2 mid (t=37.0) —
  previously overlapping, now clean** (headline ends well above
  the 6-line caption); **Step 3 mid (t=63.0) — previously
  overlapping, now clean**; Step 3 hold (t=67.5); outro (t=75.0,
  "WHAT'S NEXT?"). Contact sheet (12 frames) clean — no overlap
  visible on any beat. Evidence note: the top-level
  `evidence/explainer-sky-blue/frame_t37.0.jpg` and
  `frame_t63.0.jpg` are FIRST-PASS frames (they show the defect);
  the fixed-build frames at the same times are in
  `evidence/explainer-sky-blue/regression/` and were viewed clean
  by the regression agent AND the coordinator. Headlines match the script `display`
  strings exactly on all three steps; "STEP 1/2/3" chips and
  header counters 1/3, 2/3, 3/3 all show correctly; lightbulb
  icon present.

## Defects found and fixed — at root cause, centrally

### 1. Explainer step branch: caption strikes through the headline — first pass: 502/2467 frames OVERLAPPED

Steps 2 and 3 of the first-pass explainer render show the caption
band striking through the step headline's last line: Step 2
frames 977–1268 (t=32.57–42.27 s, 292 frames, headline line 4
"light most." × 6-line caption, 51 px vertical overlap) and
Step 3 frames 1811–2020 (t=60.37–67.33 s, 210 frames, headline
line 4 "everywhere." × 5-line caption, 9 px overlap). Step 1 was
clean (its caption sentences stay ≤4 lines).

Root cause: the new step branch reused the ask-branch fit logic,
which caps the headline's last ink line at y ≤ 830 — correct for
ask beats, where no caption band exists. But step beats ALSO draw
the caption band, which is bottom-anchored at y=830 and climbs as
high as y=578 for a 6-line sentence. All three headlines are
4 lines ending at y=624–634, so any caption sentence of ≥5 lines
struck through the headline's last line.

Fix (pipeline, at the root): the step headline now starts at
y=330 (the STEP chip above it ends ~y=315) and its last ink line
must end at or above y=560, with the leading shrinking from 60 px
until it fits (floor lh=40; if even that cannot fit, the checker
still fails the render loudly — the headline is then too long and
must be shortened in the script, not clipped). Verified by
measurement BEFORE any re-render, using the pipeline's own wrap
and font: headline bottoms 558/556/556, leaving ≥20 px clear of
the tallest caption top (578). The regression render confirms it
on every frame: explicit all-frame box scan finds **0
caption×headline overlaps**, minimum clearance 25 px (headline
bottom 556 vs tallest caption top 583). Superseded SHA
`06c7fee9…` (kept as
`explainer-sky-blue-SUPERSEDED-caption-overlap.mp4`, with its
safezone JSON and run-B copy renamed the same way).

### 2. Checker blind spot: no ("caption","headline") overlap pair — the first pass PASSED 0 failed

`layout.check_boxes` only checked overlap pairs
("subtitle","title"), ("caption","title"), ("caption","answer").
There was no ("caption","headline") pair, so the renderer's own
safe-zone check reported PASS, 0 failed, on both first-pass runs
despite visible illegibility on 502 frames. This is the same
class as the round-3 lesson (containment cannot see overlap) —
the new beat kind introduced a new text label the checker did
not know about.

Fix (pipeline, at the root): the pair list now includes
("caption","headline"). Both fixes landed together and the
regression render proves them jointly: safe-zone PASS with the
new pair enforced, and the independent all-frame scan agrees
(0 overlaps). **Rule for future beat kinds: any new text label a
branch records must be added to the checker's pair list in the
same change, and the branch's geometry must be fitted against
every other band drawn in the same beat — not merely against the
safe box.**

Each fix was followed by a full regression render + full
re-verification from scratch for the affected video. The script
JSONs were never edited.

## Regression checks — the pipeline moved under two finished videos

The two fixes (§Defects 1–2) landed in the shared `render.py` /
`layout.py` after the first-pass renders. All three videos were
therefore re-rendered once against the FINAL pipeline
(render.py `f3ee2864…`, layout.py `4a14c1ac…`, synth/caption/icons
unchanged) and SHA-compared:

| Video | First-pass SHA | Regression SHA | Result |
|---|---|---|---|
| Trivia r6 | `63e755c5…` (3,726,905 B) | `63e755c5…` (3,726,905 B) | **IDENTICAL** — required: no step beats, no headline boxes; the fix cannot touch it. Safe-zone still 0 failed. |
| Riddle r6 | `251199c9…` (4,180,488 B) | `251199c9…` (4,180,488 B) | **IDENTICAL** — required: same reason. Safe-zone still 0 failed. |
| Explainer | `06c7fee9…` (4,559,397 B) | `6948bf60…` (4,647,848 B) | **DIFFER** — required: headline geometry changed (y=360→330, leading fit to y≤560). Overlap scan 0; all frames verified clean. |

The trivia and riddle finals stand as first-pass builds, now
proven identical against the final pipeline. The explainer
regression build is promoted as the final; the old SHA is
SUPERSEDED (above) and must not be published.

**Process lesson (round-4/5 lesson, applied):** the pipeline was
frozen before fanning out, and the freeze held for the first pass.
The new beat kind is exactly the case the freeze + regression
pattern exists for: the defect was found by a sibling agent's
frame viewing (not by the checker), fixed centrally, and the
regression discipline caught the drift — every video re-rendered
and re-verified against the final pipeline. The freeze + regression
pattern works and stays. One refinement from this round: a new
beat kind needs its own frame-viewing pass on the FIRST render,
because the checker only knows the overlap pairs it was told
about — the explainer agent's viewing is what caught this.

## M6 keyword routine (§11) — applied

| Video | Topic phrase | Queue | Evidence | Where it appears |
|---|---|---|---|---|
| EXP-014 trivia | `general knowledge quiz` | same as EXP-005/011 | **UNEVIDENCED** — CSI check NOT yet run | Intro speak (first sentence), intro title `GENERAL KNOWLEDGE QUIZ`, description first line |
| EXP-015 riddles | `riddles with answers` | same as EXP-006/012 | **UNEVIDENCED** — CSI check NOT yet run | Intro speak, intro title `RIDDLES WITH ANSWERS`, description first line |
| EXP-016 explainer | `why is the sky blue` | new phrase | **UNEVIDENCED** — CSI check NOT yet run | Intro speak (first sentence), intro title `WHY IS THE SKY BLUE`, description first line |

No phrase is described as a verified CSI content gap anywhere in
these scripts — the factory has still not opened CSI (§5.7). The
first CSI read remains an open task (it needs the logged-in
browser session); it can promote or drop these phrases before the
next round, and the experiment-log entries must record the phrases
as UNEVIDENCED in CSI.

Descriptions (in each script JSON, `caption` field, to be typed
verbatim at upload): 195 / 172 / 213 characters, phrase first, one
comment prompt, 5 hashtags each (M6 cap). The explainer's prompt
is a question ("What should science answer next?") rather than a
score prompt — the format has no score; this is recorded, not
hidden.

## The scripts

### EXP-014 — Trivia round 6, general knowledge (HOOKS.md #8)

Intro promise: "This is a general knowledge quiz — five questions.
Pause the video on each one, and try it before I reveal the
answer."

- Q1 (easy opener): largest planet in the solar system → **Jupiter**.
- Q2: smallest ocean in the world → **the Arctic Ocean**.
- Q3 (common-mistake slot): capital of the United States →
  **Washington, D.C.**, not New York City.
- Q4: deepest lake in the world → **Lake Baikal**.
- Q5 (hardest last): which planet spins backwards? → **Venus**.
- Outro: score recap + comment ask + follow for round 7.

### EXP-015 — Riddle round 6 (HOOKS.md #1, adapted)

Intro: "These are riddles with answers — three everyday riddles.
Can you solve all three before the answers?" All three riddles
are original wording; answers are everyday objects; no answer
repeats rounds 1–5 (echo, shadow, towel, bookmark, traffic
light, pencil, clock, key, mirror, sponge, candle, stamp,
umbrella, scissors, refrigerator).

- R1: **a wallet** — holds your money but never spends a cent;
  folds in half but is not paper; lives in your pocket but never
  walks. (Common wrong guess: a bank — it never folds or lives
  in your pocket.)
- R2: **a pillow** — soft and white, you rest your head on it
  every night; never sleeps but helps you sleep. (Common wrong
  guess: a cloud — it never sits on your bed.)
- R3: **a ladder** — has steps but never walks; helps you reach
  the top but never climbs. (Common wrong guess: stairs — they
  are fixed in place and never lean on a wall.)

### EXP-016 — Explainer debut (HOOKS.md #1, adapted)

Intro: "Why is the sky blue? The answer is simpler than you
think, and it comes in three steps."

- Step 1: **Sunlight looks white — but it holds every color.**
  White light is all the colors of the rainbow; rainbows are
  sunlight bending through raindrops.
- Step 2: **Tiny air molecules scatter blue light most.**
  Blue travels in shorter waves, so the air scatters it far more
  than red — Rayleigh scattering.
- Step 3: **Scattered blue reaches your eyes from everywhere.**
  The air has no color, but the scattered blue fills the sky.
- Outro: the sunset coda (light travels farther, blue is
  scattered away, sunsets turn red and gold) + "What should
  science answer next?" + follow for the answer.

## Fact-checking (every trivia answer / riddle answer / explainer step verified before rendering)

| Item | Answer | Source |
|---|---|---|
| Largest planet? | Jupiter | NASA, "Jupiter Facts" / "Planet Sizes and Locations in Our Solar System" — https://science.nasa.gov/solar-system/planet-sizes-and-locations-in-our-solar-system/ |
| Smallest ocean? | The Arctic Ocean | NOAA Ocean Exploration, "Which ocean is the smallest?" — https://oceanexplorer.noaa.gov/ocean-fact/smallest-ocean/ |
| Capital of the US? | Washington, D.C. | WorldAtlas, "What Is the Capital of the United States of America?" — https://www.worldatlas.com/articles/what-is-the-capital-of-the-united-states-of-america.html |
| Deepest lake? | Lake Baikal | Britannica, "Lake Baikal" — https://www.britannica.com/place/Lake-Baikal |
| Which planet spins backwards? | Venus | NASA Space Place, "All About Venus" — https://spaceplace.nasa.gov/all-about-venus/en/ |
| Riddle R1 | A wallet | Merriam-Webster, "wallet" — https://www.merriam-webster.com/dictionary/wallet |
| Riddle R2 | A pillow | Merriam-Webster, "pillow" — https://www.merriam-webster.com/dictionary/pillow |
| Riddle R3 | A ladder | Merriam-Webster, "ladder" — https://www.merriam-webster.com/dictionary/ladder |
| Sky blue, step 1 | Sunlight holds every color | NASA Space Place, "Why Is the Sky Blue?" — https://spaceplace.nasa.gov/blue-sky/en/ |
| Sky blue, step 2 | Blue scatters most (Rayleigh) | NASA Space Place, "Why Is the Sky Blue?" — https://spaceplace.nasa.gov/blue-sky/en/ ; Scientific American, "Why Is the Sky Blue?" — https://www.scientificamerican.com/article/why-is-the-sky-blue/ |
| Sky blue, step 3 | Scattered blue fills the sky | NASA Space Place, "Why Is the Sky Blue?" — https://spaceplace.nasa.gov/blue-sky/en/ |
| Sunset coda | Red/gold sunsets | NASA Space Place, "Why Is the Sky Blue?" — https://spaceplace.nasa.gov/blue-sky/en/ |

**Honest caveats, recorded in the scripts' `explain` fields:**
- **Lake Baikal (Q4):** sources differ slightly on the exact
  maximum depth — Britannica 5,315 ft (1,620 m), Guinness 5,387
  ft (1,642 m) — so the video states no precise depth; it states
  only "deepest lake" + "about a fifth of the world's fresh
  water" (agreed by both).
- **Venus (Q5):** thick clouds mean no observer on the surface
  would see a sharp sunrise; the west-rising Sun is the geometric
  fact, not a photographed view from the ground.
- **Washington, D.C. (Q3):** New York City was a temporary capital
  in 1789–1790, which partly explains the confusion; it has never
  been the permanent capital.
- **Sky blue, step 1:** a rainbow needs rain and low sun behind
  the viewer — the video says only that sunlight bending through
  rain is what a rainbow is.
- **Sky blue, step 2:** violet light is scattered even more
  strongly than blue, but the sky looks blue because sunlight
  holds more blue than violet and human eyes are more sensitive
  to blue.
- **Sky blue, step 3:** no caveat beyond the step itself — the
  air has no color; the blue is the scattered light.

No item was dropped for failing verification — all 13 first-choice
items verified from the opened sources above. No question, riddle,
clue, or explainer step repeats rounds 1–5 (scripted check: 130
old questions/clues + 48 old answers compared, 0 repeats).

## M3 / M4 / M5 / DESIGN_RULES compliance (checked by script)

- Every answer beat carries `hold_after: 1.5`; every explainer
  step beat carries `hold_after: 1.5`; score recap and CTA only
  in the outro; each ask opens with a gap-creating lead, not a
  bare number.
- Foothold + guess test on every item; difficulty rises (easy
  opener → hardest last); one common-mistake item per round
  (Washington, D.C. Q3; bank R1; the explainer's step 2 corrects
  the "air is blue" intuition).
- **Reveal spoken text ≤95 characters in all 5 trivia reveals**
  (longest: Lake Baikal, 95 chars over 2 sentences, max 2 caption
  lines per sentence — the Rule 3 limit is ≤4 caption lines, and
  the checker enforces caption∩answer overlap on every frame).
  Longer facts live in `explain`, not in the spoken reveal.
- **Step sentences ≤157 characters** (longest: step 2's middle
  sentence, 6 caption lines, top y=578) — the new step-headline
  fit (bottom ≤560) plus the checker pair bound this; a future
  step sentence longer than ~160 characters would need its own
  geometry check, and the checker now fails loudly if it
  overlaps.
- Descriptions 172–213 characters, 5 hashtags each, phrase first.
- American spelling/vocabulary throughout; US customary units
  (feet, miles) in spoken reveals; no unmeasured pass-rate claim
  ("only geniuses", "only 1%", "nobody can") anywhere; no
  loss-threat or personal-streak language (M4 rules 3–4); the
  counter is the series' ("Follow for round 7").
- British-marker grep (`maths|colour|favourite|realise|rub it out|
  kilometre|centimetre|biscuit|flat|lift`): **0 matches** across
  all three scripts.

Validation run: all three JSONs parse; all descriptions 150–300
chars with ≤5 hashtags; no repeated question/answer vs rounds
1–5; descriptions distinct across the three scripts and distinct
from EXP-011/012/013 descriptions.

## Publish order and descriptions (for the next three runs)

| Experiment | Publish run | Video file (SHA256) | Description (verbatim) |
|---|---|---|---|
| EXP-014 | 01:45 run, 2026-11-27 | `prototype-6/trivia-quiz-round-6.mp4` (`63e755c5…`) | General knowledge quiz — five questions. Pause on each one and answer before I do — how many did you get? Drop your score in the comments! 🧠 #GeneralKnowledge #Trivia #Quiz #QuizTime #BrainTeaser |
| EXP-015 | 07:45 run, 2026-11-27 | `prototype-6/riddle-round-6.mp4` (`251199c9…`) | Riddles with answers — three everyday riddles, ten seconds each. Can you solve all three? Drop your score in the comments! 🧠 #Riddle #Riddles #BrainTeaser #Puzzle #QuizTime |
| EXP-016 | 13:45 run, 2026-11-27 | `prototype-6/explainer-sky-blue.mp4` (`6948bf60…`) | Why is the sky blue? Three simple steps — sunlight, tiny air molecules, and your eyes. What should science answer next? Tell me in the comments! 🧠 #Science #WhyIsTheSkyBlue #LearnOnTikTok #ScienceFacts #DidYouKnow |

**Publish script:** `~/workspace/tiktok-session/publish_exp014.py`
is prepared (copied from `publish_exp013.py`; OUT
`publish-exp014/` created; VIDEO = trivia-quiz-round-6.mp4;
CAPTION verified character-identical to the trivia script JSON;
EXP-013's video ID 7712476335930674454 added to
KNOWN_VIDEO_IDS, now 14 IDs). `py_compile` OK; `diff` vs
`publish_exp013.py` shows ONLY the intended fields (docstring
identity, OUT, VIDEO, CAPTION, experiment label, + EXP-013 ID).
The VIDEO file SHA was verified independently by the coordinator
(`63e755c5…`, matches this report). **NOT run** — EXP-014
publishes at the 01:45 run (2026-11-27). For EXP-015/EXP-016 the
publishing run copies `publish_exp014.py`, changing VIDEO /
CAPTION / OUT and adding the previous video's ID to
KNOWN_VIDEO_IDS (and mkdirs the OUT dir before launching with
tee, per the EXP-007 runbook note). **Check-script pattern note
(recurring copy defect — for the next run):** when a check script
is copied (e.g. `check_exp013_status.py` → `check_exp014_status.py`),
change THREE things — the video ID **and** the CAPTION **and**
the OUT dir — and verify all three before running; the EXP-005,
EXP-006, EXP-007 and EXP-008 runs each caught a stale field in
the copy. Measurement windows: 7 days from each publish; judged
with the other Day-6 videos a week later (needs ≥1,000 views to
judge).

## What remains (for the loop run — NOT done here)

1. Publish EXP-014 at the 01:45 run (2026-11-27) with
   `publish_exp014.py` under `xvfb-run -a` with venv-playwright +
   `PLAYWRIGHT_BROWSERS_PATH`; AI label ON verified three ways +
   independent verification (Studio Content + public page). Record
   the video ID, description and phrase (UNEVIDENCED in CSI) in
   `factory/EXPERIMENT_LOG.md`. Check Studio Analytics traffic
   sources after the publish (standing rule: investigate any
   distribution anomaly immediately).
2. Publish EXP-015 at the 07:45 run and EXP-016 at the 13:45 run
   the same way (prepare their publish scripts from
   `publish_exp014.py` first; copy the check script with new ID +
   CAPTION + OUT dir).
3. Update STATE.md / RUNLOG.md from the loop run. Do NOT push to
   GitHub from the loop (Mohamed's rule: pushes only from the main
   chat while he is present — the new round-6 files join the
   pending-push list).
4. The M6 keyword routine's first CSI read is still open — it
   needs the logged-in browser session and can promote or drop
   these phrases before round 7.
5. Next round (round 7): the explainer format now has its first
   data point (EXP-016, judged 2026-12-04); a second explainer
   (new question, same step structure) is the natural follow-up
   if the format is to be judged fairly — one video cannot judge
   a format. A second explainer reuses the step branch unchanged.
6. The frame-0 cover fix (round 5) holds on all three videos this
   round. The ten already-published videos before EXP-011 still
   carry the old pop-in cover (title invisible at literal frame
   0). That is recorded as a known property of the published
   back-catalogue; no re-publish is proposed (leave videos up —
   90-day For You window, no quick deletes, Rule 5).

## What this does NOT prove

- That the M6 phrases carry search demand — none has a CSI
  reading yet. That is the next evidence step, not a claim in
  this report.
- That the Personal Dare hook, the Direct Question hook on
  riddles, or the explainer format beats the round-5/round-4
  controls — only the 7-day Studio windows can say that. No
  winner is declared here.
- That the explainer format is proven by one video — EXP-016 is
  the debut data point, not a verdict; the format is judged when
  its window closes and a second explainer exists.
- That the voice sounds natural or American — `af_heart` is judged
  by audience data, per the ownership rule.

## Notes / observations (not failures)

- ffprobe counts one frame fewer than the renderer wrote on all
  three videos (2936 vs 2937; 2767 vs 2768; 2466 vs 2467) — the
  same tail-rounding artifact as rounds 2–5; audio is intact and
  the videos play to full length.
- During the 1.5 s post-reveal / post-step hold the caption band
  is empty (by pipeline design: captions show spoken words only,
  and nothing is spoken during the hold); the answer banner /
  step headline stays on screen. Flagged as a design observation,
  not a defect.
- Render times this round ran 198–224 s per render (shared CPU is
  1.5 cores) — the ~65–75 s estimate carried from round 3 was
  wrong for this machine, not a pipeline regression. Total
  production time for the round was ~40 minutes across 6 subagents
  plus coordination, including one real pipeline defect, its
  central fix, and three full regression re-renders.
- Whisper's transcript contains "10 seconds go" after each riddle
  (it hears the think-beat tick/bed as speech). Captions are
  suppressed during think beats by design, so it never shows on
  screen; it only inflates the transcript. Not a defect.
- The intro subtitle is not yet visible at literal t=0 (it fades
  in at 0.3 s). Only the title was in scope for the frame-0 fix;
  the title is present at t=0, so this is not a defect.
- The explainer's step captions render unspoken words dimmed by
  design (karaoke fade) — not a defect.
- Observation for the loop run (reported by the explainer
  regression agent, confirmed by the coordinator): `git status`
  in `~/workspace/muse-repo` reports "not a git repository" —
  there is no `.git` directory in the local working copy. The
  loop's GitHub sync mechanism (snapshot file) is unaffected by
  this run's work, but the next push from the main chat should
  confirm how the local copy syncs. No push was attempted here.
