# Prototype 5 — Day-5 round-5 production (2026-11-25 ~19:46–20:35 UTC)

**Status: ALL THREE VIDEOS RENDERED AND VERIFIED PASS (regression builds).**
**Purpose:** Day 5 (2026-11-26) needs 3 NEW videos for the 3/day ramp
(STATE.md Next step 14). EXP-011 publishes at the 01:45 run, EXP-012
at the 07:45 run, EXP-013 at the 13:45 run, spaced hours apart, one
at a time, AI label ON. Nothing published in this run; no push to
GitHub from this run.

## Deliverables (this directory)

| File | What it is | Planned experiment |
|---|---|---|
| `trivia-script.json` | Trivia round 5, general knowledge, 5 questions, 5 s think | EXP-011 |
| `riddle-script.json` | Riddle round 5, 3 everyday-object riddles, 10 s think | EXP-012 |
| `facts-script.json` | Facts round 2, true/false, 5 facts, 5 s think, 4 true + 1 false | EXP-013 |
| `trivia-quiz-round-5.mp4` | Rendered trivia round 5, 93.53 s — **PASS (regression build)** | EXP-011 |
| `riddle-round-5.mp4` | Rendered riddle round 5, 102.52 s — **PASS (regression build)** | EXP-012 |
| `facts-round-2.mp4` | Rendered facts round 2, 92.61 s — **PASS (regression build)** | EXP-013 |
| `FACTCHECK.md` | Per-item fact-check note with source URLs | evidence |
| `*-narration.wav`, `*-timings.json`, `*-words.json` | Narration, beat timings, Whisper word timestamps + WER | evidence |
| `segments/<id>/…` | Individual narration parts | evidence |
| `evidence/<id>/…` | Per-video evidence subdirs: contact sheets + full-res intro/outro/reveal/hold/think/frame-0 frames (viewed) | evidence |
| `regression/*.mp4`, `regression-runB/*.mp4`, `runB-*/` | Regression renders + determinism reruns + SHA256 records | evidence |
| `*-safezone.json` | Safe-zone checker results (0 failed frames each) | evidence |
| `synth.py`, `caption.py`, `render.py`, `layout.py`, `icons.py` | Build pipeline (prototype-4 copy + 2 fixes — see §Defects) | — |

All three use voice `af_heart`, 720×1280, 30 fps, the prototype-4
pipeline format (`beats` intro/ask/think/answer/outro, `hold_after:
1.5` on every answer beat, `facts`/`riddles` + sources,
`topic_phrase` + `topic_source`, `caption`).

## Slate decision — what this round tests

Round 4 tested the second-wave facts debut, the Stakes hook + harder
riddles, and a geography axis. Round 5 varies one thing per video,
each a clean single-variable test against its round-3/4 control:

1. **EXP-011 — trivia round 5, general knowledge.** Hook #3 The
   Teased Answer (new pattern for trivia): "five questions, and one
   answer is NOT what you think" — delivered by Q4, where the
   obvious answer (Everest) is wrong by the base-to-peak measure
   (Mauna Kea). Control: EXP-005 (trivia round 3). Variable: hook
   (#3 vs #5 on EXP-005).
2. **EXP-012 — riddle round 5, everyday objects.** Hook #5 The
   Common Mistake (new pattern for riddles): the intro names the
   wrong turn ("Most people guess a raincoat on the first one, and
   the clues prove them wrong") and the clues demonstrate the
   correction — a raincoat is worn and never opens or folds. Control:
   EXP-006 (riddle round 3). Variable: hook (#5 vs #8 on EXP-006).
3. **EXP-013 — facts round 2, same format, new hook.** Hook #1 The
   Direct Question, adapted: "five facts, and one of them is a myth.
   Which one?" No pass-rate claim anywhere (M5 rule 7). Control:
   EXP-008 (facts round 1). Variable: hook (#1 vs #3 on EXP-008)
   + new facts.

**Third-format decision (coordinator's, from the evidence): facts
round 2, NOT the science/history explainer.** Reasons: (1) one video
cannot judge a format — EXP-008 is a single data point and its 7-day
window has not closed (judged 2026-12-02); the facts format needs a
second data point before any verdict, and a second facts video is
exactly that. (2) It is a clean single-variable test vs EXP-008
(hook #1 vs #3, same format, new facts). (3) The explainer axis
needs a new beat structure (narrative, not quiz beats) — pipeline
work that belongs in a dedicated round, not bolted onto a production
run; it stays queued for round 6. (4) Zero pipeline risk — reuses
the proven true/false format. What this choice tests that a third
trivia/riddle variant would not: whether the facts format itself
holds up across two hook treatments and two fact sets.

## Measured results — rendered and verified 2026-11-25 ~19:56–20:35 UTC

Pipeline: copied verbatim from prototype-4 (`synth.py`,
`caption.py`, `layout.py`, `icons.py`) **plus two fixes in
`render.py`** — see §Defects below. The pipeline was FROZEN before
the parallel renders (SHAs recorded at freeze: render.py
`b71a1ee4…`, layout.py `3f888093…`, synth.py `2ee1658c…`, caption.py
`a34ec569…`, icons.py `664da9f9…`; all five `diff`-identical to
prototype-4). Synth/caption ran under
`~/workspace/venv-inspection/bin/python` (kokoro-onnx +
faster-whisper, av 12.3.0); `render.py` ran under system `python3`
(Pillow + numpy) and shells out to ffmpeg 8.1.2. Nothing was
installed or upgraded.

All three finals below are REGRESSION builds: the first-pass trivia
render failed safe-zone, and the first-pass riddle/facts renders
predate the frame-0 cover fix. See §Regression checks.

### EXP-011 — Trivia round 5 (`trivia-quiz-round-5.mp4`) — PASS (regression build)

- ffprobe: 720×1280, 30 fps, duration 93.53 s (video 93.500 s),
  2806 frames written (ffprobe counts 2805 — same off-by-one as
  rounds 2–4), H.264 + AAC, 3,746,671 bytes.
- SHA256 run A = run B =
  `17eaa43fc64a62f4838084b41c0ae043b5746d05c6cb4a4564271e7af2bd0fc3`
  — byte-identical (`cmp` confirms). Verified independently by the
  coordinator (sha256sum of final + runB copy). **This is the
  REGRESSION build** (see §Regression checks): the first-pass SHA
  `0441e300f5d5465d10fa1a154b50ba25cb94d2ffc2444dbecf41322a174d7574`
  (3,738,520 bytes) is **SUPERSEDED** — it failed safe-zone on Q4
  and must NOT be published.
- Narration: 93.53 s total, 175 words, synthesis 187.3 s (RTF
  2.00). Mix peak 0.580, RMS 0.0506.
- Captions: faster-whisper tiny.en, language en p=1.00, **WER
  0.018** (3 edits / 171 ref words), 170 words timestamped.
  The 3 edits are Whisper mishearings only ("Mauna Kea"→
  "Monarchy", 2 edits; "peregrine"→"paragrin", 1 edit) — see the
  correction in §Defects 3: they never appear on screen.
- Render time (regression build): 205.3 s; second determinism
  render 181.0 s.
- Safe-zone checker: **PASS — 2806 frames checked, 0 failed**
  (including the overlap rule).
- blackdetect: 0 black segments. freezedetect: 0 frozen segments.
  silencedetect: 0 silence segments.
- Topic phrase: **present in order** — intro transcription:
  "This is a general knowledge quiz, five questions, and one
  answer is not what you think." Status remains UNEVIDENCED in CSI.
- Full-res frames viewed: **literal frame 0** — title "GENERAL
  KNOWLEDGE QUIZ" at full scale/opacity from t=0 (the fix works);
  **frame 0 at 180×320 tile size** — title reads clearly, sits in
  the middle third (Rule 5 cover check PASS); intro (t=2.0) —
  subtitle "5 questions · One answer will surprise you" clear
  above the title, star at the right edge clear; Q4 ask (t=55.0)
  — all 7 lines fit inside the safe box (the fix confirmed);
  reveal Q4 (t=66.0, MAUNA KEA) and hold (t=69.0); think Q4
  (t=62.0, "THINK!" + 3); outro (t=91.5) — arrow at the right
  edge clear of "Comment your score · Follow for round 6".
  Contact sheet (12 frames) clean — all five answers legible
  (THE BLUE WHALE, THE HUMMINGBIRD, GREENLAND, MAUNA KEA,
  THE PEREGRINE FALCON).

### EXP-012 — Riddle round 5 (`riddle-round-5.mp4`) — PASS (regression build)

- ffprobe: 720×1280, 30 fps, duration 102.52 s (video stream
  102.516 s), 3076 frames written (ffprobe counts 3075 — same
  off-by-one), H.264 + AAC, 4,651,247 bytes.
- SHA256 run A = run B =
  `4d302ba53d06e1b26e414fd461b351cbdcc114042e397f0a238ac98531606ccf`
  — byte-identical (`cmp` confirms). Verified independently by the
  coordinator. **This is the REGRESSION build** (see §Regression
  checks): the first-pass SHA
  `d5b496940f49a16f2cd6cd392f5dd5d222e3620fb0625c3ff19f9085617ecb3b`
  (4,667,904 bytes) is **SUPERSEDED** — it passed every check but
  predates the frame-0 cover fix and must NOT be published.
- Narration: 102.52 s total, 213 words, synthesis 199.6 s (RTF
  1.95). Mix peak 0.643, RMS 0.0507.
- Captions: faster-whisper tiny.en, language en p=1.00, **WER
  0.157** (33 edits / 210 ref words), 181 words timestamped.
  This is a deterministic Whisper dropout (see §Defects 4): two
  spoken spans are missing from the transcript — answer-2's reveal
  and ask-3 part 0 — while the audio is proven correct (segment
  re-transcription). On-screen captions use the script's own text,
  so nothing wrong is shown; only answer-2's word-highlight timing
  uses the linear fallback. A caption re-run reproduced WER 0.157
  exactly (words/transcript identical; only run metadata differs).
- Render time (regression build): 232.0 s; second determinism
  render 150.2 s.
- Safe-zone checker: **PASS — 3076 frames checked, 0 failed**
  (including the overlap rule).
- blackdetect: 0 black segments. freezedetect: 0 frozen segments.
  silencedetect: 0 silence segments (think-beat audio verified
  present: volumedetect t=24–30 s mean −33.7 dB, t=55–61 s mean
  −33.8 dB — tick/bed under the countdown).
- Topic phrase: **survives verbatim** — intro words "riddles"
  and "answers," at the start of the transcript. Status remains
  UNEVIDENCED in CSI.
- Full-res frames viewed: **literal frame 0** — title "RIDDLES
  WITH ANSWERS" present at full scale/opacity (y ~410–650, inside
  the middle third); **frame 0 at 180×320 tile size** — title reads
  clearly (Rule 5 cover check PASS); intro (t=2.0) — subtitle
  "3 riddles · 10 seconds each" clear above the title; ask-1
  3-clue stack (t=21.5); think-1 (t=27.0, "THINK!" + 6); reveal-1
  (t=34.0, AN UMBRELLA) and hold (t=36.8); reveal-2 (t=64.5,
  SCISSORS — caption "Two blades that cut, but never cut
  themselves." with "Two" gold, correct text); outro (t=101.0) —
  "HOW MANY DID YOU SOLVE?" legible, arrow clear. Contact sheet
  (12 frames) clean.

### EXP-013 — Facts round 2 (`facts-round-2.mp4`) — PASS (regression build)

- ffprobe: 720×1280, 30 fps, duration 92.61 s (video stream
  92.600 s), 2779 frames written (ffprobe counts 2778 — same
  off-by-one), H.264 + AAC, 3,759,177 bytes.
- SHA256 run A = run B =
  `c7f3580b0d86c782841bb65a8c946d26fe6eb102cc4a47061358e9aeea282ad3`
  — byte-identical (`cmp` confirms). Verified independently by the
  coordinator. **This is the REGRESSION build** (see §Regression
  checks): the first-pass SHA
  `aea2994c92714bb5a5c9dd191733c39b262b92ed2d45c93fdf05ab810ba9d16a`
  (3,771,830 bytes) is **SUPERSEDED** — it passed every check but
  predates the frame-0 cover fix and must NOT be published.
- Narration: 92.61 s total, 172 words, synthesis 189.1 s (RTF
  2.04). Mix peak 0.527, RMS 0.0503.
- Captions: faster-whisper tiny.en, language en p=1.00, **WER
  0.012** (2 edits / 167 ref words), 167 words timestamped.
  The 2 edits are Whisper normalisations ("its"→"it's",
  "wombat"→"wombats") — no meaning change.
- Render time (regression build): 216.0 s; second determinism
  render 140.4 s.
- Safe-zone checker: **PASS — 2779 frames checked, 0 failed**
  (including the overlap rule).
- blackdetect: 0 black segments. freezedetect: 0 frozen segments.
  silencedetect: 0 silence segments.
- Topic phrase: **present in order** — intro transcription:
  "These are, did you know, facts, five facts…" (words "did you
  know facts" 0.56–1.28 s). Status remains UNEVIDENCED in CSI.
- Full-res frames viewed: **literal frame 0** — title "DID YOU
  KNOW FACTS" present at full scale/opacity (title-zone bright
  fraction 0.1244 vs 0.000 in the superseded build); **frame 0 at
  180×320 tile size** — title reads clearly in the middle third
  (Rule 5 cover check PASS); intro (t=2.0) — subtitle "5 facts ·
  4 true, 1 myth — spot the fake" clear above the title; TRUE
  reveal (t=17.0) and hold (t=20.5); FALSE reveal (t=50.0) —
  "FALSE", caption "False." gold; outro (t=90.5) — arrow clear,
  "YOUR SCORE?" legible. Contact sheet (12 frames) clean across
  all five facts (TRUE ×4, FALSE ×1, as promised).

## Defects found and fixed — all in the pipeline (prototype-5/render.py)

### 1. Trivia ask-beat vertical overflow — trivia first pass: 211/2806 frames FAILED

Q4's question — "Which mountain is the tallest when measured from
its base to its peak?" — wraps to **7 lines** at the question font.
The 7th line, "peak?", had ink box y 801–850, i.e. its bottom sat
**10 px below the safe-box bottom edge (y=840)**. Root cause: the
trivia ask branch drew the question at fixed y=360 with 72 px
leading and **no fit-to-safe-box logic** — unlike the riddle
branch, which fits the clue stack into y 340→830 via `fit_stack`.
The other four questions fit; only Q4's 7-line wrap overflowed.

Fix (pipeline, at the root): the ask branch now shrinks the leading
from 72 px until the question block's last ink line ends at or above
y=830 (floor lh=40; if even that cannot fit, the safe-zone checker
still fails the render loudly — the question is then too long and
must be shortened in the script, not clipped). Verified by
measurement before any re-render, using the pipeline's own wrap and
font: Q4 fits at lh=68 (bottom 826); every other ask in all three
scripts keeps lh=72 with unchanged bottoms — the fix is a no-op for
all fitting content. Superseded SHA
`0441e300f5d5465d10fa1a154b50ba25cb94d2ffc2444dbecf41322a174d7574`
(kept as `trivia-quiz-round-5-SUPERSEDED-safezone-fail.mp4`).

### 2. Frame-0 cover: intro title invisible at t=0 — ALL videos, pre-existing

The intro title used `pop_scale(lt, 0.5)` + `fade_alpha(lt, 0.3)`:
at lt=0 the scale is 0.8 and the alpha is 0 — the title is fully
invisible at literal frame 0 and only fully in at ~0.33 s. The
facts first-pass agent measured the title-zone bright fraction at
t=0 as **0.000**; the riddle first-pass agent found the same. The
agent also measured round-4 `facts-round-1.mp4` frame 0 the same
way — **0.000 there too**: every video published so far shares
this. TikTok web upload takes the first frame as the cover by
default, and DESIGN_RULES.md Rule 5 requires the title to read at
tile size on frame 0 — so the default cover of every video so far
showed header + star + stripes but no topic title. Round 4 never
actually tested literal frame 0 (it viewed t=2.0/5.0); this round
is the first where the rule was applied literally, and it caught
a real systematic issue.

Fix (pipeline, at the root): the INTRO title is pasted at full scale
and opacity from t=0. Frame 0 stays live (Rule 3): the stripe field
moves every frame, the progress dot advances, and the subtitle
fades in at 0.3 s. The outro title keeps its pop/fade — it is not a
cover. Verified on all three regression builds: title-zone bright
fraction 0.1244 at t=0 (facts), titles legible at 180×320 tile size
in the middle third on all three. Superseded SHAs
`aea2994c…` (facts) and `d5b49694…` (riddle) — both passed every
other check but predate this fix and must NOT be published.

**Near-miss during this fix (caught before any render):** the first
edit accidentally dropped the `elif kind == "outro":` line, which
would have run the outro code inside the intro branch and left
outro beats blank — the file still compiled. Caught by reading the
edited region back and repaired; `diff` vs prototype-4/render.py
after the repair shows exactly the two intended changes and nothing
else. Lesson: read back every pipeline edit in full before
dispatching renders; `py_compile` alone cannot catch a
logic-level deletion.

### 3. CORRECTION — the "Monarchy" caption worry was wrong (no defect)

The first-pass trivia report flagged that Whisper heard "Mauna Kea"
as "Monarchy", so the Q4 reveal caption would read "Monarchy…"
while the banner said MAUNA KEA. The coordinator repeated that
premise when ruling it a non-blocking non-defect. The regression
agent verified against the render and the code (`render.py:414`:
`disp_words = p["speak"].split()`): **captions are drawn from the
script's own speak text; Whisper words supply only timing/count.**
Frame t=66.0 reads "Mauna Kea." and t=67.5 reads "From its base, it
beats Everest." The "Monarchy"/"paragrin" mishearings exist only
in the transcript and the WER count — they never appear on screen.
There is no caption defect at all, not even a non-blocking one.
The same mechanism bounds the riddle WER finding below: on-screen
caption text is always the script's text.

### 4. Riddle WER 0.157 — deterministic Whisper dropout, audio proven correct

faster-whisper tiny.en drops two whole spoken spans from the
transcript: answer-2's reveal ("Scissors. Two blades that cut, but
never cut themselves.") and ask-3 part 0 ("Riddle three, the last
one — the trickiest of the three. Clue one: I hum all day, but I
never sing."). Also "An umbrella" → "In umbrella". Round-4 WERs
were 0.000–0.052, so this is a real caption-measurement regression.

Proved it is a Whisper dropout, not bad audio: the riddle
first-pass agent re-transcribed the two segment files standalone —
both correct. The coordinator re-ran `caption.py` on the full
narration once: **WER 0.157 reproduced exactly** (words and
transcript identical to the first pass; only run metadata —
load/transcribe seconds, RSS — differs). The dropout is
deterministic on the full-audio context, so no further re-run can
fix it, and none was attempted beyond the one retry. Accepted and
recorded: the narration is correct; the on-screen caption text is
the script's own text (see §Defects 3); only answer-2's
word-highlight timing uses the linear time-fraction fallback, and
the viewed reveal-2 frame shows correct text with correct
highlight. WER here measures transcript quality, not video
quality. The first-pass `words.json` is kept as
`riddle-round-5-words-firstpass-WER0157.json`.

Each fix was followed by a full regression render + full
re-verification from scratch for the affected videos. The script
JSONs were never edited.

## Regression checks — the pipeline moved under two finished videos

The two fixes (§Defects 1–2) landed in the shared `render.py`
after the first-pass renders. All three videos were therefore
re-rendered once against the FINAL pipeline and SHA-compared:

| Video | First-pass SHA | Regression SHA | Result |
|---|---|---|---|
| Trivia r5 | `0441e300…` (3,738,520 B) | `17eaa43f…` (3,746,671 B) | **DIFFER** — required: Q4 leading fix + frame-0 title fix change pixels. Q4 ask frame confirms all 7 lines fit; frame 0 confirms title present. |
| Riddle r5 | `d5b49694…` (4,667,904 B) | `4d302ba5…` (4,651,247 B) | **DIFFER** — required: intro frames changed (title present at t=0). All other frames verified clean; safe-zone still 0 failed. |
| Facts r2 | `aea2994c…` (3,771,830 B) | `c7f3580b…` (3,759,177 B) | **DIFFER** — required: intro frames changed (bright fraction 0.000 → 0.1244 at t=0). All other frames verified clean; safe-zone still 0 failed. |

All three regression builds passed the FULL suite (safe-zone 0
failed, black/freeze/silence 0, byte-identical determinism renders,
intro + outro + literal frame-0 frames viewed clean) and were
promoted as the finals. The old SHAs are SUPERSEDED (above) and
must not be published.

**Process lesson (round-4 lesson, applied):** the pipeline was
frozen before fanning out, and the three render agents were told
not to touch it — the freeze held for the first pass. The two fixes
then landed centrally and the regression discipline caught the
drift: every video re-rendered and re-verified against the final
pipeline. The freeze + regression pattern works and stays.

**Incident (recovered, no impact):** a runtime restart killed the
facts agent's first run-B render and the riddle agent's first run-B
render mid-flight, leaving truncated partial MP4s ("moov atom not
found", 3,145,776 B each). Both agents deleted the partials and
re-rendered cleanly from scratch; the reported run-B SHAs are from
the completed second attempts and match run A exactly. Shared
`regression/` and `regression-runB/` directories held siblings'
files under distinct filenames — no collisions.

**Evidence note:** regression agents used per-video evidence
subdirectories (`evidence/<id>/`) as required — no overwrite of a
sibling's frame occurred this round (the round-4 caveat does not
recur).

## M6 keyword routine (§11) — applied

| Video | Topic phrase | Queue | Evidence | Where it appears |
|---|---|---|---|---|
| EXP-011 trivia | `general knowledge quiz` | same as EXP-005 | **UNEVIDENCED** — CSI check NOT yet run | Intro speak (first sentence), intro title `GENERAL KNOWLEDGE QUIZ`, description first line |
| EXP-012 riddles | `riddles with answers` | same as EXP-006 | **UNEVIDENCED** — CSI check NOT yet run | Intro speak, intro title `RIDDLES WITH ANSWERS`, description first line |
| EXP-013 facts | `did you know facts` | same as EXP-008 | **UNEVIDENCED** — CSI check NOT yet run | Intro speak (first sentence), intro title `DID YOU KNOW FACTS`, description first line |

No phrase is described as a verified CSI content gap anywhere in
these scripts — the factory has still not opened CSI (§5.7). The
first CSI read remains an open task (it needs the logged-in
browser session); it can promote or drop these phrases before the
next round, and the experiment-log entries must record the phrases
as UNEVIDENCED in CSI.

Descriptions (in each script JSON, `caption` field, to be typed
verbatim at upload): 196 / 197 / 167 characters, phrase first, one
score prompt, 5 hashtags each (M6 cap).

## The scripts

### EXP-011 — Trivia round 5, general knowledge (HOOKS.md #3)

Intro promise: "This is a general knowledge quiz — five questions,
and one answer is NOT what you think. Can you spot it?"

- Q1 (easy opener): largest mammal in the world → **the blue whale**.
- Q2: only bird that can fly backwards → **the hummingbird**.
- Q3 (common-mistake slot): largest island in the world →
  **Greenland**, not Australia.
- Q4 (the teased answer): tallest mountain base-to-peak →
  **Mauna Kea** (~33,500 ft), not Everest (29,032 ft above sea level).
- Q5 (hardest last): fastest bird in the world → **the peregrine
  falcon** (~242 mph in a dive).
- Outro: score recap + comment ask + follow for round 6.

### EXP-012 — Riddle round 5 (HOOKS.md #5)

Intro: "These are riddles with answers — three everyday riddles.
Most people guess a raincoat on the first one, and the clues prove
them wrong." All three riddles are original wording; answers are
everyday objects; no answer repeats rounds 1–4 (echo, shadow,
towel, bookmark, traffic light, pencil, clock, key, mirror, sponge,
candle, stamp).

- R1: **an umbrella** — opens when the rain starts, folds away
  when it stops; keeps you dry but gets wet itself. (Common wrong
  guess: raincoat — worn, never opens or folds.)
- R2: **scissors** — two blades, never cut themselves; need two
  fingers to work, have no hands. (Common wrong guess: knife —
  one blade.)
- R3: **a refrigerator** — hums all day, never sings; keeps food
  cold, never feels cold. (Common wrong guess: freezer — it
  freezes food solid, it does not just keep it cold.)

### EXP-013 — Facts round 2 (HOOKS.md #1, adapted)

Intro: "These are did you know facts — five facts, and one of them
is a myth. Which one?" (No pass-rate claim, per M5 rule 7.)

- F1 (TRUE): Cleopatra lived closer to the Moon landing than to the
  Great Pyramid.
- F2 (TRUE): a day on Venus is longer than a year on Venus.
- F3 (FALSE, the myth): you swallow eight spiders a year in your
  sleep.
- F4 (TRUE): wombats poop in cubes.
- F5 (TRUE, hardest): there are more possible chess games than atoms
  in the universe.
- Outro: score recap + comment ask + follow for round 6.

## Fact-checking (every trivia answer / fact verified before rendering)

| Item | Answer | Source |
|---|---|---|
| Largest mammal? | The blue whale | National Geographic, "Blue whale, facts and photos" — https://www.nationalgeographic.com/animals/mammals/facts/blue-whale |
| Only bird that flies backwards? | The hummingbird | Arizona-Sonora Desert Museum, "Costa's Hummingbird" — https://www.desertmuseum.org/kids/facts/print.php?animal=Costa's Hummingbird |
| Largest island? | Greenland, not Australia | WorldAtlas, "Why Australia Is A Continent But Greenland Is An Island" — https://www.worldatlas.com/islands/why-australia-is-a-continent-but-greenland-is-an-island.html |
| Tallest mountain base-to-peak? | Mauna Kea (~33,500 ft) | Surfer (citing NOAA), "Hawaii's Hidden Mountain Is Taller Than Everest" — https://www.surfer.com/news/hawaii-mauna-kea-worlds-tallest-mountain |
| Fastest bird? | The peregrine falcon, ~242 mph dive | Mass.gov (MassWildlife), "Peregrine Falcon" — https://www.mass.gov/info-details/peregrine-falcon |
| Riddle R1 | An umbrella | Merriam-Webster, "umbrella" — https://www.merriam-webster.com/dictionary/umbrella |
| Riddle R2 | Scissors | Merriam-Webster, "scissors" — https://www.merriam-webster.com/dictionary/scissors |
| Riddle R3 | A refrigerator | Merriam-Webster, "refrigerator" — https://www.merriam-webster.com/dictionary/refrigerator |
| Cleopatra closer to Moon landing? | True | WorldAtlas — https://www.worldatlas.com/articles/so-cleopatra-lived-closer-in-time-to-the-first-lunar-landing-than-the-great-pyramids.html |
| Venus day longer than its year? | True | Purdue University (VOSS), "Venus" — https://engineering.purdue.edu/vossmod/venus.php |
| Swallow 8 spiders a year asleep? | False — a myth | Britannica, "Do We Really Swallow Spiders In Our Sleep?" — https://www.britannica.com/story/do-we-really-swallow-spiders-in-our-sleep |
| Wombats poop cubes? | True | Smithsonian Magazine — https://www.smithsonianmag.com/smart-news/scientists-have-solved-mystery-how-wombats-poop-cubes-180976898/?hl=en-AU |
| More chess games than atoms? | True (Shannon number) | Wikipedia, "Shannon number" — https://en.wikipedia.org/wiki/Shannon_number |

**Honest caveats, recorded in the scripts' `explain` fields:**
- **Greenland (Q3):** no strict scientific definition of a
  continent; the island/continent line is a convention.
- **Mauna Kea (Q4):** where the base starts is debated (USGS total
  ~10,211 m, Guinness 10,205 m); Everest remains highest above sea
  level. The spoken reveal says "from its base, it beats Everest"
  and gives the ~33,500 ft figure in the explain, not as a spoken
  absolute.
- **Peregrine falcon (Q5):** 242 mph is dive speed only; level
  flight is ~40–60 mph. The spoken reveal says "It dives at about
  240 miles per hour."
- **Cleopatra (F1):** the Great Pyramid construction date (~2560
  BCE) is approximate.
- **Venus (F2):** "day" means one full rotation (243 Earth days);
  sunrise-to-sunrise is only ~117 days, shorter than the year.
- **Chess (F5):** 10^120 is Shannon's lower-bound estimate for
  games of typical length, not an exact count; counting only
  sensible games gives a far smaller number.

No item was dropped for failing verification — all 13 first-choice
items verified from the opened sources above. No question, riddle,
or fact repeats rounds 1–4 (scripted check: 66 old questions/clues
+ 39 old answers compared, 0 repeats; the 5 flagged "answer
repeats" are only the TRUE/FALSE verdict labels shared with round
1's format, not content).

## M3 / M4 / M5 / DESIGN_RULES compliance (checked by script)

- Every answer beat carries `hold_after: 1.5`; score recap and CTA
  only in the outro; each ask opens with a gap-creating lead, not a
  bare number.
- Foothold + guess test on every item; difficulty rises (easy
  opener → hardest last); one common-mistake item per round
  (Greenland Q3, raincoat R1, spiders F3 — plus Mauna Kea Q4 and
  chess F5 as second common-mistake slots).
- **Reveal spoken text ≤59 characters in all 13 reveals** (limit:
  ≤4 caption lines, ~75 characters comfortable per Rule 3) — the
  Q4-overwrite defect class from round 2 cannot recur from length
  alone. Longer facts live in `explain`, not in the spoken reveal.
- Descriptions 167–197 characters, 5 hashtags each, phrase first.
- American spelling/vocabulary throughout; US customary units
  (feet, miles) in spoken reveals; no unmeasured pass-rate claim
  ("only geniuses", "only 1%", "nobody can") anywhere; no
  loss-threat or personal-streak language (M4 rules 3–4); the
  counter is the series' ("Follow for round 6").
- British-marker grep (`maths|colour|favourite|realise|rub it out|
  kilometre|centimetre|biscuit|flat|lift`): **0 matches** across
  all three scripts.

Validation run: all three JSONs parse; all reveals ≤80 chars; all
descriptions 150–300 chars with ≤5 hashtags; no repeated question/
answer vs rounds 1–4; descriptions distinct across the three
scripts and distinct from EXP-005/006/007/008/009/010 descriptions.

## Publish order and descriptions (for the next three runs)

| Experiment | Publish run | Video file (SHA256) | Description (verbatim) |
|---|---|---|---|
| EXP-011 | 01:45 run, 2026-11-26 | `prototype-5/trivia-quiz-round-5.mp4` (`17eaa43f…`) | General knowledge quiz — five questions, and one answer is NOT what you think. How many can you get right? Drop your score in the comments! 🧠 #GeneralKnowledge #Trivia #Quiz #QuizTime #BrainTeaser |
| EXP-012 | 07:45 run, 2026-11-26 | `prototype-5/riddle-round-5.mp4` (`4d302ba5…`) | Riddles with answers — three everyday riddles, ten seconds each. A raincoat sounds right on the first one — is it? Drop your score in the comments! 🧠 #Riddle #Riddles #BrainTeaser #Puzzle #QuizTime |
| EXP-013 | 13:45 run, 2026-11-26 | `prototype-5/facts-round-2.mp4` (`c7f3580b…`) | Did you know facts — five facts, and one of them is a myth. Can you spot the fake? Drop your score in the comments! 🧠 #DidYouKnow #Facts #TrueOrFalse #Trivia #QuizTime |

**Publish script:** `~/workspace/tiktok-session/publish_exp011.py`
is prepared (copied from `publish_exp010.py`; OUT
`publish-exp011/` created; VIDEO = trivia-quiz-round-5.mp4;
CAPTION verified character-identical to the trivia script JSON;
EXP-010's video ID 7712105224067976470 added to
KNOWN_VIDEO_IDS, now 11 IDs). `py_compile` OK; `diff` vs
`publish_exp010.py` shows ONLY the intended fields (docstring
identity, OUT, VIDEO, CAPTION, experiment label, + EXP-010 ID).
The VIDEO file SHA was verified independently by the coordinator
(`17eaa43f…`, matches this report). **NOT run** — EXP-011
publishes at the 01:45 run (2026-11-26). For EXP-012/EXP-013 the
publishing run copies `publish_exp011.py`, changing VIDEO /
CAPTION / OUT and adding the previous video's ID to
KNOWN_VIDEO_IDS (and mkdirs the OUT dir before launching with
tee, per the EXP-007 runbook note). **Check-script pattern note
(recurring copy defect — for the next run):** when a check script
is copied (e.g. `check_exp010_status.py` → `check_exp011_status.py`),
change THREE things — the video ID **and** the CAPTION **and**
the OUT dir — and verify all three before running; the EXP-005,
EXP-006, EXP-007 and EXP-008 runs each caught a stale field in
the copy. Measurement windows: 7 days from each publish; judged
with the other Day-5 videos a week later (needs ≥1,000 views to
judge).

## What remains (for the loop run — NOT done here)

1. Publish EXP-011 at the 01:45 run (2026-11-26) with
   `publish_exp011.py` under `xvfb-run -a` with venv-playwright +
   `PLAYWRIGHT_BROWSERS_PATH`; AI label ON verified three ways +
   independent verification (Studio Content + public page). Record
   the video ID, description and phrase (UNEVIDENCED in CSI) in
   `factory/EXPERIMENT_LOG.md`. Check Studio Analytics traffic
   sources after the publish (standing rule: investigate any
   distribution anomaly immediately).
2. Publish EXP-012 at the 07:45 run and EXP-013 at the 13:45 run
   the same way (prepare their publish scripts from
   `publish_exp011.py` first; copy the check script with new ID +
   CAPTION + OUT dir).
3. Update STATE.md / RUNLOG.md from the loop run. Do NOT push to
   GitHub from the loop (Mohamed's rule: pushes only from the main
   chat while he is present — the new round-5 files join the
   pending-push list).
4. The M6 keyword routine's first CSI read is still open — it
   needs the logged-in browser session and can promote or drop
   these phrases before round 6.
5. Next round (round 6): the science/history explainer axis is
   queued (see §Slate decision) — it needs a new beat structure,
   so plan it as a dedicated design round, not a production bolt-on.
6. The frame-0 cover fix changes the intro of every video from
   round 5 onward. The ten already-published videos (EXP-001
   through EXP-010) still carry the old pop-in cover (title
   invisible at literal frame 0). That is recorded here as a known
   property of the published back-catalogue; no re-publish is
   proposed (leave videos up — 90-day For You window, no quick
   deletes, Rule 5).

## What this does NOT prove

- That the M6 phrases carry search demand — none has a CSI
  reading yet. That is the next evidence step, not a claim in
  this report.
- That the Teased Answer hook, the Common Mistake hook on
  riddles, or the Direct Question hook on facts beats the round-3/4
  controls — only the 7-day Studio windows can say that. No winner
  is declared here.
- That the facts format is proven by two videos — EXP-013 is the
  second data point, not a verdict; the format is judged when the
  EXP-008/EXP-013 windows close.
- That the voice sounds natural or American — `af_heart` is judged
  by audience data, per the ownership rule.

## Notes / observations (not failures)

- ffprobe counts one frame fewer than the renderer wrote on all
  three videos (2805 vs 2806; 3075 vs 3076; 2778 vs 2779) — the
  same tail-rounding artifact as rounds 2–4; audio is intact and
  the videos play to full length.
- During the 1.5 s post-reveal hold the caption band is empty (by
  pipeline design: captions show spoken words only, and nothing
  is spoken during the hold); the answer banner stays on screen.
  Flagged as a design observation, not a defect.
- Render times this round ran 140–232 s per render (shared CPU is
  1.5 cores) — the ~65–75 s estimate carried from round 3 was
  wrong for this machine, not a pipeline regression. Total
  production time for the round was ~50 minutes across 7 subagents
  plus coordination, including one failed first pass, two pipeline
  fixes, and three full regression re-renders.
- Whisper's transcript contains "10 seconds go" after each riddle
  (it hears the think-beat tick/bed as speech). Captions are
  suppressed during think beats by design, so it never shows on
  screen; it only inflates the transcript. Not a defect.
- The intro subtitle is not yet visible at literal t=0 (it fades
  in at 0.3 s). Only the title was in scope for the frame-0 fix;
  the title is present at t=0, so this is not a defect.
