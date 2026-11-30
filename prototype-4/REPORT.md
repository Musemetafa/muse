# Prototype 4 — Day-4 round-4 production (2026-11-24 ~20:00–20:45 UTC)

**Status: ALL THREE VIDEOS RENDERED AND VERIFIED PASS.**
**Purpose:** Day 4 (2026-11-25) needs 3 NEW videos for the 3/day ramp
(STATE.md Next step 8). EXP-008 publishes at the 01:45 run, EXP-009
at the 07:45 run, EXP-010 at the 13:45 run, spaced hours apart, one
at a time, AI label ON. Nothing published in this run; no push to
GitHub from this run.

## Deliverables (this directory)

| File | What it is | Planned experiment |
|---|---|---|
| `facts-script.json` | Did-you-know facts, true/false, 5 facts, 5 s think | EXP-008 |
| `riddle-script.json` | Riddle round 4, 3 hard riddles, 10 s think | EXP-009 |
| `trivia-geography-script.json` | Geography trivia, 5 questions, 5 s think | EXP-010 |
| `facts-round-1.mp4` | Rendered facts round, 94.68 s — **PASS** | EXP-008 |
| `riddle-round-4.mp4` | Rendered riddle round 4, 95.43 s — **PASS (regression build)** | EXP-009 |
| `trivia-quiz-round-4-geography.mp4` | Rendered geography trivia, 90.83 s — **PASS (regression build)** | EXP-010 |
| `*-narration.wav`, `*-timings.json`, `*-words.json` | Narration, beat timings, Whisper word timestamps + WER | evidence |
| `segments/<id>/…` | Individual narration parts | evidence |
| `*-contact-sheet.jpg`, `*-frame-*.jpg` | Contact sheets + full-res intro/outro/reveal/hold frames (viewed) | evidence |
| `runB/*.mp4`, `regression/*.mp4` | Determinism reruns + regression renders + SHA256 records | evidence |
| `*-safezone.json` | Safe-zone checker results (0 failed frames each) | evidence |
| `synth.py`, `caption.py`, `render.py`, `layout.py`, `icons.py` | Build pipeline (prototype-3 copy + 4 fixes — see §Defects) | — |

All three use voice `af_heart`, 720×1280, 30 fps, the prototype-3
pipeline format (`beats` intro/ask/think/answer/outro, `hold_after:
1.5` on every answer beat, `facts`/`riddles` + sources,
`topic_phrase` + `topic_source`, `caption`).

## Slate decision — what this round tests

Round 3 tested M3 rules + hook #5/#8 on familiar formats and a
themed trivia axis (school subjects). Round 4 varies three things
at once, one per video, so each video is a clean single-variable
test against its round-3 control:

1. **EXP-008 — second-wave format debut (did-you-know facts).**
   The niche decision's second wave (facts, then history/science
   explainers) had no render format yet. This video adapts it to
   the existing beat pipeline as a **true/false round**: each fact
   is presented as a claim, the viewer guesses true/false in the
   5 s think, the reveal is TRUE/FALSE + one short why sentence.
   That keeps the M3 guess test and the pipeline intact — no new
   format code. Hook #3 The Teased Answer (new pattern for the
   factory): "Five facts that sound made up. Four of them are
   true — one is a myth. Can you spot the fake?" The promise is
   checkable in the video (4 true, 1 false — verified below).
   Control: EXP-005 (trivia round 3). Variable: format
   (true/false facts vs quiz questions).
2. **EXP-009 — riddle round 4, harder + new hook.** Hook #2 The
   Stakes (new pattern for riddles): "Three hard riddles. Thirty
   seconds of thinking time." The timer is real (10 s think per
   riddle = 30 s total); the score already exists naturally in
   the outro ("How many did you solve?") — no score was invented
   to use the pattern. Topic phrase "hard riddles" (seed queue
   #6) is the difficulty axis vs round 3's everyday riddles.
   Control: EXP-006 (riddle round 3). Variable: hook (#2 vs #8)
   + difficulty.
3. **EXP-010 — geography trivia, new topic axis + new hook.**
   Hook #1 The Direct Question, **adapted**: the pattern's
   example line "Only 1 in 10 people get this one right" is an
   unmeasured pass-rate claim and is BANNED by M5 rule 7, so it
   is used nowhere; the intro is "Five geography questions. Can
   you answer all five?" Topic phrase "geography quiz" (seed
   queue #9) is a single-topic axis vs round 3's mixed and
   school-subjects rounds. Control: EXP-005. Variable: topic
   axis (geography vs general knowledge).

## Measured results — rendered and verified 2026-11-24 ~20:05–20:42 UTC

Pipeline: copied verbatim from prototype-3 (`synth.py`,
`caption.py`, `layout.py`, `icons.py`) **except four fixes in
`render.py`** — see §Defects below. Synth/caption ran under
`~/workspace/venv-inspection/bin/python` (kokoro-onnx +
faster-whisper, av 12.3.0); `render.py` ran under system `python3`
(Pillow + numpy) and shells out to ffmpeg 8.1.2. Nothing was
installed or upgraded.

### EXP-008 — Did-you-know facts (`facts-round-1.mp4`) — PASS

- ffprobe: 720×1280, 30 fps, duration 94.682 s, 2841 frames written
  (ffprobe counts 2840 — same off-by-one as rounds 2–3), H.264 +
  AAC, 3,679,495 bytes.
- SHA256 run A = run B =
  `e79564f174f2ac515b1c0accc26a2a8421365e7791f4bf4e3c89eb35745c7cff`
  — byte-identical (`cmp` confirms). Verified independently by the
  coordinator (sha256sum of final + runB copy).
- Narration: 94.68 s total, 171 words, synthesis ~55 s. Mix peak
  0.574, RMS 0.0505.
- Captions: faster-whisper tiny.en, language en p=1.00, **WER
  0.000** (0 edits / 167 ref words), 167 words timestamped.
- Render time: ~65–75 s per run (final build; earlier superseded
  builds similar).
- Safe-zone checker: **PASS — 2841 frames checked, 0 failed**
  (including the overlap rule).
- blackdetect: 0 black segments. freezedetect: 0 frozen segments.
  silencedetect: 0 silence segments.
- Topic phrase: **present in order** — intro transcription:
  "These are, did you know, facts? Five facts that sound made
  up…" (Whisper inserts punctuation; the words "did you know
  facts" appear in order in the first sentence). Status remains
  UNEVIDENCED in CSI.
- Full-res frames viewed: intro (t=5.0) — star icon at the right
  edge clear of all text, subtitle "5 facts · 4 true, 1 myth —
  spot the fake" clear of the 3-line title "DID YOU KNOW FACTS";
  outro (t=91.682) — arrow at the right edge clear of "Comment
  your score · Follow for round 5", title "YOUR SCORE?" legible;
  reveal (t=17.0) and hold (t=20.5) — checkmark, green ANSWER
  banner, "TRUE", caption "True." highlighted gold at the reveal.
  Contact sheet (12 frames) clean across all 5 facts.

### EXP-009 — Riddle round 4 (`riddle-round-4.mp4`) — PASS (regression build)

- ffprobe: 720×1280, 30 fps, duration 95.429 s (video stream
  95.400 s), 2863 frames written (ffprobe counts 2862 — same
  off-by-one), H.264 + AAC, 4,133,975 bytes.
- SHA256 run A = run B =
  `cdc68aa9172e92d93d38d695adf11660e9bda2ae49a8c44a62dd3ad22d258bd1`
  — byte-identical (`cmp` confirms). Verified independently by the
  coordinator. **This is the REGRESSION build** (see §Regression
  checks): the first-pass SHA
  `474976dce7b79081ffff43e10501fe9812e856ce3034f60d754b5c6ad28a4b23`
  (4,131,799 bytes) is **SUPERSEDED** — the final pipeline's
  fixes changed its pixels.
- Narration: 95.43 s total, 196 words, synthesis 172.5 s (RTF
  1.81 — shared CPU is 1.5 cores; render times ran 139–193 s per
  run this round, vs the ~65–75 s estimate). Mix peak 0.576, RMS
  0.0493.
- Captions: faster-whisper tiny.en, language en p=1.00, **WER
  0.0206** (4 edits / 194 ref words), 194 words timestamped. All
  4 edits are Whisper number normalisations ("Thirty"→"30",
  "Ten"→"10" ×3). WER was measured on the original narration and
  not re-measured for the regression build (audio untouched;
  pipeline fixes are visual-only).
- Render time (regression build): 138.7 s; second determinism
  render 78.0 s.
- Safe-zone checker: **PASS — 2863 frames checked, 0 failed**
  (including the overlap rule).
- blackdetect: 0 black segments. freezedetect: 0 frozen segments.
  silencedetect: 0 silence segments (think-beat audio verified
  present: volumedetect t=18–25 s mean −33.8 dB — tick/bed under
  the countdown).
- Topic phrase: **survives verbatim** — intro words "hard"
  (0.38–0.74 s) and "riddles," (0.74–1.12 s). Status remains
  UNEVIDENCED in CSI.
- Full-res frames viewed: intro title card (t=2.0 — the intro
  beat ends at 4.47 s, so t=5.0 is already ask beat 1) — star at
  the right edge clear, subtitle "3 riddles · 10 seconds each"
  clears the star, "HARD RIDDLES" legible; outro (t=92.43) —
  arrow at the right edge clear of the two-line subtitle; reveal
  (t=29.0, A SPONGE) and hold (t=31.5), reveal-2 (t=58.0,
  A CANDLE), 3-clue ask stack (t=14.0), think frame (t=20.0,
  "THINK! 7") — all clean, no overlap. Contact sheet (12 frames)
  clean.

### EXP-010 — Geography trivia (`trivia-quiz-round-4-geography.mp4`) — PASS (regression build)

- ffprobe: 720×1280, 30 fps, duration 90.827 s (video stream
  90.80 s), 2725 frames written (ffprobe counts 2724 — same
  off-by-one), H.264 + AAC, 3,404,159 bytes.
- SHA256 run A = run B =
  `e56b44463ef4dd1f42503ad8d1636e024134373d579f7e0c5c0b97a34c10918e`
  — byte-identical (`cmp` confirms). Verified independently by the
  coordinator. **This is the REGRESSION build** (see §Regression
  checks): the first-pass SHA
  `78d13fd74d4508a6343a5fa0850efd70cd9a687e387bca73759698e7a05998e4`
  (3,404,564 bytes) is **SUPERSEDED** — the final pipeline's
  fixes changed its pixels.
- Narration: 90.83 s total, 160 words, synthesis RTF 1.95. Mix
  peak 0.576, RMS 0.0500.
- Captions: faster-whisper tiny.en, language en p=1.00, **WER
  0.052** (8 edits / 155 ref words), 154 words timestamped.
  Substantive edits: "warm-up"→"warmup", "Grand Canyon in"→
  "Grand Canyon Inn", "US"→"U.S.", "six point six"→"6.6"; the
  rest punctuation/casing. WER was measured on the original
  narration and not re-measured for the regression build (audio
  untouched; pipeline fixes are visual-only).
- Render time (regression build): 121.9 s; second determinism
  render 63.7 s.
- Safe-zone checker: **PASS — 2725 frames checked, 0 failed**
  (including the overlap rule).
- blackdetect: 0 black segments. freezedetect: 0 frozen segments.
  silencedetect: 0 silence segments.
- Topic phrase: **survives verbatim** — intro words "geography"
  (0.60–0.94 s) and "quiz," (0.94 s+); transcript opens "This is
  a geography quiz, five geography questions." Status remains
  UNEVIDENCED in CSI.
- Full-res frames viewed: intro mid (t=2.5) — title "GEOGRAPHY
  QUIZ" legible, subtitle "5 questions · From easy to hardest"
  clear of the title, star at the right edge clear of all text
  (the intro beat ends at 4.97 s, so t=5.0 shows the transition
  and was also viewed); outro (t=87.83) — "YOUR SCORE?" legible,
  subtitle clear, caption "Did the river question catch you?"
  legible, arrow clear; reveal (t=16.5, RUSSIA) and hold (t=19.8)
  — green ANSWER pill + "RUSSIA" clean. Contact sheet (12 frames):
  all five answers legible (RUSSIA, ARIZONA, OTTAWA, THE
  MISSOURI RIVER, THE ATACAMA DESERT).

## Defects found and fixed — all in the pipeline (prototype-4/render.py)

### 1. Outro arrow kisses the "C" of "Comment" — FIXED (coordinator, before rendering)

Measured, not guessed: round 3's outro subtitle wraps to 3 lines
("Comment your score" / "below · Follow for round" / "4"); with
3 lines the subtitle top is y=264, and its first line starts at
x=111.5 — while the 48 px arrow icon at (104, 294) spans polygon
x 87–122, y 282–306. Real overlap of a few px. The same latent
collision existed for the intro star with any wide first line
(round 4's riddle intro would have collided).

Fix (pipeline, at the root): the intro star and outro arrow now
paste at the RIGHT edge (616, 294). Centred text never extends
past x=520 there, so the icons are clear by 72 px at that height.
Ask/think/answer icons stay at x=104. Verified in place on all
three videos' intro and outro frames (see §Measured results).
`diff` vs prototype-3/render.py shows this change plus the three
fixes below, and nothing else.

### 2. Header-label overflow — facts run A #1: 2841/2841 frames FAILED

The facts format string "DID YOU KNOW FACTS / TRUE OR FALSE" is
621 px at 28 pt — it ran past the safe-box right edge (640) and
under the counter. Fix: `draw_header` now auto-fits the label
font down (to 20 pt here) to the space left of the counter (or
the full safe width when there is no counter). Short labels never
trigger the shrink. Superseded SHA
`03b1db1d818f2ff63e4204f3f3041cdbf45e293e9b9768b0a336f6e72cb40171`
(kept as `facts-round-1-SUPERSEDED-safezone-fail.mp4`).

### 3. Caption 1 px left overhang — facts run A #2: 11 frames FAILED

Root cause: "True." has a glyph ink bbox starting at −1 px, and
centring used nominal width, ignoring ink bearings — a full-width
(440 px) caption line's ink sat at x=79, 1 px outside the safe
box (t≈60.77–61.1). Fix: centring is by INK box in both
`draw_lines_centered_r` and `draw_caption` (subtract `bb[0]`,
clamp the right ink edge to 520). Superseded SHA
`878acf8eff69d35cc4b34d7a2639f1df1e3aab1dd48e2402e81bc13ff1b89467`
(kept as `facts-round-1-SUPERSEDED2-caption-1px.mp4`).

### 4. Caption first-word highlight lag — seen by eye on the facts reveal frame

Whisper timestamps each answer's opening "True,"/"False," up to
~0.3 s *before* the TTS part start (trim boundaries differ), so
the old start-time window dropped it and it stayed faint while
spoken. Fix: `draw_caption` now matches words by end-time on the
lower edge (a word still sounding at part start belongs to that
part; inter-part gaps ≥0.6 s keep neighbours out). Verified fixed:
"True." is gold at t=17.0. Superseded SHA
`d985dc254b6d0f736bb2639f42e70d271e310230d701ff1290713cbe27931b4e`
(kept as `facts-round-1-SUPERSEDED3-caption-window.mp4`).

Each facts fix was followed by a fresh run A + run B and full
re-verification from scratch. The script JSON was never edited.

## Regression checks — the pipeline moved under two finished videos

The three facts fixes (§Defects 2–4) landed in the shared
`render.py` while the riddle and geography renders were already
done. Both were therefore re-rendered once against the FINAL
pipeline and SHA-compared — the same discipline as round 3's
EXP-006 regression check:

| Video | First-pass SHA | Regression SHA | Result |
|---|---|---|---|
| Riddle r4 | `474976dc…` (4,131,799 B) | `cdc68aa9…` (4,133,975 B) | **DIFFER** — pixel diff confirms real change (intro t=2.0: 15.7% pixels changed; reveal t=29.0: 13.4%; outro identical). Pattern matches fixes 2 (ink-box re-centring) and 3 (caption-window highlight); fix 1 did not trigger. |
| Geography r4 | `78d13fd7…` (3,404,564 B) | `e56b4446…` (3,404,159 B) | **DIFFER** — PSNR old-vs-new over all 2724 frames: 1914 identical, 810 differing, avg 45.17 dB, worst 32.63 dB (frame 2410, answer 5). Magnified diff shows changes only on glyph edges of centred lines and caption highlight words — ≤1 px re-centring (fix 2) + highlight changes (fix 3). No layout, overlap, or safe-zone defect introduced. Fix 1 did not trigger. |

Both regression builds passed the FULL suite (safe-zone 0
failed, black/freeze/silence 0, intro + outro frames viewed
clean) and were promoted as the finals, with a second
determinism render each confirming A==B on the new build. The
old SHAs are SUPERSEDED (above) and must not be published. The
facts video needed no regression check — it was rendered last,
from the final pipeline.

**Process lesson:** parallel rendering against a shared pipeline
file is unsafe when one agent may fix that file mid-run. Next
round: either render sequentially, or freeze the pipeline file
before fanning out (copy it per video, or fix-then-freeze). The
regression check caught the drift this time; it must stay a
required step whenever the pipeline changes after a render.

**Evidence caveat:** the two regression agents shared one
`regression/` directory; the geography agent's `frame-5.0.jpg`
was overwritten by the riddle agent's file of the same name
(29,499 B → 44,626 B). Both frames had already been viewed before
the overwrite, so the visual verification stands; only that one
evidence JPG on disk is no longer the geography frame. Use
per-video evidence subdirectories next round.

## M6 keyword routine (§11) — applied

| Video | Topic phrase | Queue | Evidence | Where it appears |
|---|---|---|---|---|
| EXP-008 facts | `did you know facts` | new phrase | **UNEVIDENCED** — CSI check attempted 2026-11-24: https://www.tiktok.com/csi returns a login wall via text fetch; this run has no live-browser access, so no CSI data exists | Intro speak (first sentence), intro title `DID YOU KNOW FACTS`, caption first line |
| EXP-009 riddles | `hard riddles` | §12 #6 | **UNEVIDENCED** — CSI check NOT yet run | Intro speak, intro title `HARD RIDDLES`, caption first line |
| EXP-010 geography | `geography quiz` | §12 #9 | **UNEVIDENCED** — CSI check NOT yet run | Intro speak, intro title `GEOGRAPHY QUIZ`, caption first line |

No phrase is described as a verified CSI content gap anywhere in
these scripts — the factory has still not opened CSI (§5.7). The
first CSI read remains an open task (it needs the logged-in
browser session); it can promote or drop these phrases before the
next round, and the experiment-log entries must record the phrases
as UNEVIDENCED in CSI.

Captions (in each script JSON, `caption` field, to be typed verbatim
at upload): 166–192 characters, phrase first, one score prompt,
5 hashtags each (M6 cap).

## The scripts

### EXP-008 — Did-you-know facts, true/false (HOOKS.md #3)

Intro promise: "Five facts that sound made up. Four of them are
true — one is a myth. Can you spot the fake?"

- F1 (TRUE): Honey never goes bad — sealed honey lasts thousands
  of years.
- F2 (TRUE): Bananas are berries, but strawberries are not.
- F3 (FALSE, common-mistake slot): Goldfish remember for only
  three seconds — a myth; they remember for months.
- F4 (TRUE): The Eiffel Tower grows taller in summer — about six
  inches.
- F5 (TRUE, hardest): Sharks are older than trees — by tens of
  millions of years.
- Outro: score recap + comment ask + follow for round 5.

### EXP-009 — Riddle round 4 (HOOKS.md #2)

Intro: "Three hard riddles. Thirty seconds of thinking time. How
many can you solve?" All three riddles are original wording;
answers are everyday objects; no answer repeats rounds 1–3
(echo, shadow, towel, bookmark, traffic light, pencil, clock,
key, mirror).

- R1: **a sponge** — drinks all day but never thirsty; full of
  holes but holds water. (Common-mistake note: many guess towel.)
- R2: **a candle** — melts as it burns; gives light but not the
  sun. (Common-mistake note: many guess light bulb.)
- R3: **a stamp** — travels the world from one small corner;
  carries a picture but not a photo.

### EXP-010 — Geography trivia (HOOKS.md #1, adapted)

Intro: "This is a geography quiz — five geography questions. Can
you answer all five?" (No pass-rate claim, per M5 rule 7.)

- Q1 (easy opener): largest country in the world → **Russia**
  (~6.6 million square miles).
- Q2: what US state is the Grand Canyon in → **Arizona**.
- Q3 (common-mistake slot): capital of Canada → **Ottawa**, not
  Toronto.
- Q4 (common-mistake slot): longest river in the United States →
  **the Missouri River**, not the Mississippi.
- Q5 (hardest last): driest place on Earth → **the Atacama
  Desert** (obvious wrong guess: the Sahara).
- Outro: score recap + comment ask + follow for round 5.

## Fact-checking (every trivia answer / fact verified before rendering)

| Item | Answer | Source |
|---|---|---|
| Honey never goes bad? | True — sealed honey lasts thousands of years | Open Culture (citing Smithsonian), "Why Ancient Egyptian Honey Remains Edible After 3,000 Years" — https://www.openculture.com/2026/05/why-ancient-egyptian-honey-remains-edible-after-3000-years.html |
| Bananas berries? | True — bananas are berries, strawberries are not | LibreTexts Biology, "5.3: Fruits" — https://bio.libretexts.org/@api/deki/pages/59258/pdf/5.3%253A%2bFruits.pdf |
| Goldfish 3-second memory? | False — they remember for months | Live Science, "Do goldfish really have a 3-second memory?" — https://www.livescience.com/goldfish-memory.html |
| Eiffel Tower grows in summer? | True — about six inches taller | Interesting Engineering, "Explained: The physics behind Eiffel Tower's growing height in summer" — https://interestingengineering.com/culture/the-eiffel-tower-grow-taller-each-summer |
| Sharks older than trees? | True — by tens of millions of years | Syfy Wire, "How Old Are Sharks? Older Than Trees…" — https://www.syfy.com/syfy-wire/how-old-are-sharks-older-than-trees-the-north-star-more |
| Largest country? | Russia, ~6.6M sq mi | Worldometer, "Largest Countries in the World by Area" (17,098,242 km² / 6,601,668 mi²) |
| Grand Canyon state? | Arizona | National Park Service, "Grand Canyon National Park Trip Planner" — https://www.nps.gov/grca/learn/news/upload/trip-planner-grca.pdf |
| Capital of Canada? | Ottawa, not Toronto | PrepScholar, "Capital City of Canada: Why Ottawa?" — https://blog.prepscholar.com/what-is-the-capital-of-canada |
| Longest US river? | Missouri River, not Mississippi | Missouri Dept. of Conservation, "Big Rivers" — https://mdc.mo.gov/discover-nature/habitats/rivers-streams/big-rivers |
| Driest place on Earth? | Atacama Desert, not Sahara | NASA Astrobiology, "The Driest Place on Earth" — https://astrobiology.nasa.gov/news/the-driest-place-on-earth/ |

**Honest caveats, recorded in the scripts' `explain`/`fact` fields:**
- **Honey (F1):** the story of archaeologists *tasting*
  3,000-year-old tomb honey is poorly documented folklore; the
  spoken reveal only claims sealed honey lasts thousands of years,
  which the chemistry supports.
- **Eiffel Tower (F4):** the tower's own site gives ~15 cm / ~6 in,
  but Snopes and others dispute whether the true vertical rise is
  that large (15 cm may be the sway). The reveal says "about six
  inches" — the commonly cited figure — and the caveat is in
  `explain`.
- **Sharks (F5):** the 450-million-year shark figure rests on
  disputed scales; undisputed teeth are ~410M years, first trees
  ~385M, forests ~360M — sharks still come first on any dating,
  so the spoken reveal avoids exact numbers ("by tens of millions
  of years").
- **Missouri River (Q4):** the Missouri–Mississippi gap is tiny
  (~2,341 vs ~2,340 mi) and exact lengths vary by measurement
  method — some sources list the Missouri up to 2,540 mi to its
  farthest source. The spoken reveal avoids the numbers ("It beats
  the Mississippi by a hair").

No question, riddle, or fact repeats rounds 1–3 (checked by
script against all earlier script JSONs: 49 prior questions/
answers compared, PASS).

## M3 / M4 / M5 / DESIGN_RULES compliance (checked by script)

- Every answer beat carries `hold_after: 1.5`; score recap and CTA
  only in the outro; each ask opens with a gap-creating lead, not a
  bare number.
- Foothold + guess test on every item; difficulty rises (easy
  opener → hardest last); one common-mistake item per round
  (goldfish F3, sponge R1, Ottawa Q3 — plus Missouri Q4 and
  Atacama Q5 as second common-mistake slots).
- **Reveal spoken text 49–64 characters in all 13 reveals**
  (limit: ≤4 caption lines, ~75 characters comfortable per Rule
  3) — the Q4-overwrite defect class from round 2 cannot recur
  from length alone. Longer facts live in `explain`, not in the
  spoken reveal.
- Captions 166–192 characters, 5 hashtags each, phrase first.
- American spelling/vocabulary throughout; US customary units
  (miles, inches) in spoken reveals; no unmeasured pass-rate claim
  ("only geniuses", "only 1%", "nobody can") anywhere; no
  loss-threat or personal-streak language (M4 rules 3–4); the
  counter is the series' ("Follow for round 5").
- British-marker grep (`maths|colour|favourite|realise|rub it out|
  kilometre|centimetre|biscuit|flat|lift`): **0 matches** across
  all three scripts.

Validation run: all three JSONs parse; all reveals ≤80 chars; all
captions 150–300 chars with ≤5 hashtags; no repeated question/
answer vs rounds 1–3; captions distinct across the three scripts
and distinct from EXP-005/006/007 captions.

## Publish order and captions (for the next three runs)

| Experiment | Publish run | Video file (SHA256) | Caption (verbatim) |
|---|---|---|---|
| EXP-008 | 01:45 run, 2026-11-25 | `prototype-4/facts-round-1.mp4` (`e79564f1…`) | Did you know facts — five facts that sound made up. Four are true, one is a myth. Can you spot the fake? Drop your score in the comments! 🧠 #DidYouKnow #Facts #TrueOrFalse #Trivia #QuizTime |
| EXP-009 | 07:45 run, 2026-11-25 | `prototype-4/riddle-round-4.mp4` (`cdc68aa9…`) | Hard riddles — three everyday riddles, ten seconds each. How many can you solve? Drop your score in the comments! 🧠 #Riddle #Riddles #HardRiddles #BrainTeaser #Puzzle |
| EXP-010 | 13:45 run, 2026-11-25 | `prototype-4/trivia-quiz-round-4-geography.mp4` (`e56b4446…`) | Geography quiz — five questions, from the biggest country to the driest desert. How many can you get right? Drop your score in the comments! 🌍 #Geography #GeographyQuiz #Trivia #Quiz #QuizTime |

**Publish script:** `~/workspace/tiktok-session/publish_exp008.py`
is prepared (copied from `publish_exp007.py`; OUT
`publish-exp008/` created; VIDEO = facts-round-1.mp4; CAPTION
verified character-identical to the facts script JSON;
EXP-007's video ID 7711734381240651031 added to
KNOWN_VIDEO_IDS, now 8 IDs). `py_compile` OK; `diff` vs
`publish_exp007.py` shows ONLY the intended fields (OUT, VIDEO,
CAPTION, experiment label, + EXP-007 ID). **NOT run** — EXP-008
publishes at the 01:45 run (2026-11-25). For EXP-009/EXP-010 the
publishing run copies `publish_exp008.py`, changing VIDEO /
CAPTION / OUT and adding the previous video's ID to
KNOWN_VIDEO_IDS (and mkdirs the OUT dir before launching with
tee, per the EXP-007 runbook note). Measurement windows: 7 days
from each publish; judged with the other Day-4 videos a week
later (needs ≥1,000 views to judge).

## What remains (for the loop run — NOT done here)

1. Publish EXP-008 at the 01:45 run (2026-11-25) with
   `publish_exp008.py` under `xvfb-run -a` with venv-playwright +
   `PLAYWRIGHT_BROWSERS_PATH`; AI label ON verified three ways +
   independent verification (Studio Content + public page). Record
   the video ID, caption and phrase (UNEVIDENCED in CSI) in
   `factory/EXPERIMENT_LOG.md`.
2. Publish EXP-009 at the 07:45 run and EXP-010 at the 13:45 run
   the same way (prepare their publish scripts from
   `publish_exp008.py` first).
3. Update STATE.md / RUNLOG.md from the loop run. Do NOT push to
   GitHub from the loop (Mohamed's rule: pushes only from the main
   chat while he is present — the new round-4 files join the
   pending-push list).
4. The M6 keyword routine's first CSI read is still open — it
   needs the logged-in browser session and can promote or drop
   these phrases before round 5.
5. Next round: freeze the pipeline file before fanning out
   parallel renders (see §Regression checks process lesson), and
   use per-video evidence subdirectories under `regression/`.

## What this does NOT prove

- That the M6 phrases carry search demand — none has a CSI
  reading yet. That is the next evidence step, not a claim in
  this report.
- That the facts format, the Stakes hook, or geography trivia
  beats the round-3 controls — only the 7-day Studio windows can
  say that. No winner is declared here.
- That the voice sounds natural or American — `af_heart` is judged
  by audience data, per the ownership rule.

## Notes / observations (not failures)

- ffprobe counts one frame fewer than the renderer wrote on all
  three videos (2840 vs 2841; 2862 vs 2863; 2724 vs 2725) — the
  same tail-rounding artifact as rounds 2–3; audio is intact and
  the videos play to full length.
- During the 1.5 s post-reveal hold the caption band is empty (by
  pipeline design: captions show spoken words only, and nothing
  is spoken during the hold); the answer banner stays on screen.
  Flagged as a design observation, not a defect.
- Render times this round ran 120–195 s per render (shared CPU is
  1.5 cores), vs the ~65–75 s estimate carried from round 3 —
  the estimate was wrong for this machine, not a pipeline
  regression.
