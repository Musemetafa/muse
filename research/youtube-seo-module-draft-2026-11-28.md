# Module 13 (draft) — Cross-platform distribution: YouTube Shorts

**DRAFT ONLY — do not merge into `factory/LEARNING.md` without review.**
**Proposed queue position:** Module 13 — Cross-platform distribution (Shorts / Reels), D17.
Pulled forward out of queue order, like M18 was: the owner ordered a YouTube channel on
2026-11-28 00:15 UTC as a diagnostic second platform for the TikTok zero-reach problem, and
the next factory decision (channel creation + first Shorts) needs this knowledge now.
**Level: LEARNING.** Nothing here is proven about our own videos — no YouTube data exists
yet. These rules rest on YouTube's own statements plus the best practitioner measurement
found; the hypotheses H-YT-1–H-YT-4 still have to run.
**Evidence:** `research/youtube-seo-2026-11-28.md` (full report, all claims cited with
evidence strength). **Checklists:** `research/youtube-channel-checklist-2026-11-28.md`.

**Honest gaps from the module:** the handles Help page, the subtitles Help page, the
playlists Help page, the pinned-comments Help page, the "How YouTube search works" page,
the "Set default upload settings" Help page, the verification-badge page, and the
TeamYouTube Oct 1, 2026 community post were not opened directly — their claims rest on
convergent secondaries and are labelled OFFICIAL-2ND; verify each in Studio at creation
time. The exact "engaged view" threshold is not published by YouTube. The 45% Shorts
Creator Pool share is OFFICIAL-2ND (Sept 2022 announcement via secondaries).

---

## Rules adopted from Module 13 (draft)

### Discovery and the measurable gate

1. **"Shown in feed" is the gate, and it is measurable.** YouTube Studio → Analytics →
   Content → "Shorts" chip reports "Shown in feed" (times the Short showed in the Shorts
   Feed) and "How many chose to view" (% who viewed vs swiped away). This is the
   impression count TikTok's web Studio never gave us (gated behind 100 views). Never
   judge a Short without reading "Shown in feed" first: **0 = never sampled = inconclusive,
   not a failure**; > 0 with chose-to-view ≈ 0% = sampled and rejected by viewers (evidence
   about the content); > 0 with engaged views > 0 = distribution won. ([OFFICIAL] Help,
   "Content tab analytics tips: Shorts".)
2. **Ranking signals, in YouTube's own order:** (1) % of viewers who chose to view (vs
   ignore / "not interested"), (2) average view duration and average % viewed, (3) likes
   and post-watch survey results. Personalization cues: Shorts/channels enjoyed before,
   topics/themes watched, trending songs/sampled audio engaged with. External factors:
   topic interest, competition, seasonality. YouTube "has no opinion about what type of
   Shorts you make" and "doesn't favor any particular format". ([OFFICIAL] Help, "Search &
   discovery tips: Shorts".)
3. **No minimum posting cadence.** "There is no minimum posting cadence required for your
   videos to perform well." Any frequency advice ("post 1–3 a day") is practitioner claim,
   not YouTube. The factory mirrors the TikTok cadence for paired videos **for the
   experiment's sake**, not because YouTube rewards it. ([OFFICIAL] same page.)

### Views and what they mean

4. **Compare Engaged views, never the public number alone.** Since 24 Aug 2026, public
   views count the moment a video starts to play — a viewer who swipes after 0.5 s still
   counts. The honest "someone stayed" count is **Engaged views** in Analytics → Advanced
   Mode. YPP earnings/eligibility still use engaged views / qualified views. The exact
   engaged-view threshold in seconds is **not published** — never quote one. Metrics may
   freeze or slow during verification and may take hours to appear after publish.
   ([OFFICIAL] Help, "How engagement metrics are counted".)
5. **No invented pass marks.** YouTube publishes no viewed-vs-swiped-away target (blogs
   quote 70–80% — no YouTube source), no ranking weights, no test-batch size, no "normal"
   initial view count, no dollar RPM for Shorts. Judge Shorts by comparison across our
   own videos, not by a magic number. ([OFFICIAL] absence in every official source;
   [PRACTITIONER-CLAIM] the 70–80% figure, rejected.)

### Channel setup

6. **Brand Account, same identity.** Create the channel via a Brand Account under the
   factory Gmail; name **The Quiz Teaser**, handle **@TheQuizTeaser** (check availability
   at creation). "Full settings" = name + handle + description + profile picture + banner
   + links + country/language + channel keywords + upload defaults, with the verification
   tier recorded. ([OFFICIAL] Help, "Create a YouTube channel", "Manage your channel's
   profile", "Manage your channel branding"; [INFERENCE] the Brand Account choice.)
7. **Description form.** Channel description: **1,000 characters max** ([OFFICIAL-2ND]
   YouTube Data API doc), first ~100–150 characters carry the promise (they are the search
   snippet). Video description: **5,000 characters max** ([OFFICIAL] Help, "Edit video
   settings"); first 1–2 lines carry the topic phrase and the hook; factory form mirrors
   TikTok — 150–300 characters, topic phrase first, score prompt, 3–5 topic hashtags.
   ([INFERENCE] the 150–300 range, for cross-platform comparability.)
8. **Banner and avatar.** Profile picture: JPG/GIF/BMP/PNG, ≤ 15 MB, renders at 98×98 px
   (the TikTok profile picture is reusable). Banner: minimum **2048×1152 px, 16:9**; safe
   area for text/logos **1235×338 px** at that size (1546×423 at the recommended
   2560×1440); ≤ 6 MB. Design at 2560×1440, keep all text/logos in the central safe
   strip. ([OFFICIAL] Help, "Manage your channel branding".)
9. **Phone verification is a recorded blocker, not a launch blocker.** The channel can be
   created and Shorts uploaded without it (Standard features). Custom thumbnails need
   Intermediate (phone verification); related-video links and pinned comments need Advanced
   (phone + channel history or ID verification). **Never borrow or fake a phone number.**
   Launch without custom thumbnails; the auto thumbnail should be the frame-0 title card
   — verify at upload. ([OFFICIAL] Help, "See and unlock features with phone
   verification".)
10. **Upload defaults set once, at creation.** Visibility **Unlisted** (upload, finish
    metadata, check, then publish); language **English (United States)**; category
    **Entertainment**; licence Standard; comments on. Defaults apply only to browser
    uploads. Audience: **"No, it's not made for kids"** on every upload (COPPA — a legal
    setting, not SEO). ([OFFICIAL-2ND] Help, "Set default upload settings"; [INFERENCE]
    the factory's default values.)

### Video SEO for Shorts

11. **Title is the title field.** Title limit **100 characters** (no `<` or `>`); topic
    phrase first, under ~60 characters for clean mobile display. On YouTube the title
    field IS the title — use the same wording as the on-screen title card. (Contrast
    with TikTok, where the on-screen text is the title and the upload field is the
    description.) ([OFFICIAL] Help, "Edit video settings"; [PRACTITIONER-CLAIM] the
    ~60-character display guidance.)
12. **Hashtags: 3–5 topic tags, no #Shorts.** Up to 3 description hashtags appear by the
    video title; **more than 60 hashtags = all ignored**; over-tagging may remove the
    video from uploads or search. The "15 hashtags" figure is an old rule replaced in
    2021. **#Shorts is not required** — YouTube classifies by aspect ratio + duration
    automatically. Never #fyp/#foryou/#viral; never a tag for a topic the video does not
    cover. ([OFFICIAL] Help, "Find playlists & videos using hashtags"; [PRACTITIONER-DATA]
    the #Shorts consensus.)
13. **Tags are not a lever.** "Tags can be useful if the content of your video is
    commonly misspelled. Otherwise, tags play a minimal role in your video's discovery."
    Title, thumbnail, and description matter more. Tag field: 500 characters total. Fill
    it with the same 3–5 topic words for completeness; never treat tags as a ranking
    lever; never paste tags into the description (spam policy). ([OFFICIAL] Help, "Add
    tags to your YouTube videos".)
14. **No end screens or cards on Shorts.** They are a long-form feature and do not render
    in the Shorts feed, even if Studio lets you add them. The substitutes are the
    related-video link (after upload, Advanced access), a pinned comment (Advanced
    access), the channel page, and an on-screen/verbal CTA inside the video.
    ([PRACTITIONER-DATA] unanimous across creator guides; [OFFICIAL] Help, "Add a related
    video to your Short".)
15. **Playlists per series.** One playlist per series (Quiz Shorts, Riddles, Two Truths
    and a Lie, Synonyms); add each Short to its series playlist at upload. "Playlists"
    is a reported traffic source in Shorts Analytics. ([OFFICIAL-2ND] YouTube playlists
    help.)

### AI disclosure

16. **Answer "No" on the 'AI use' survey — and record it.** Disclosure is required only
    for photorealistic AI content (a real person saying/doing something they didn't;
    altered footage of a real event/place; a realistic scene that didn't occur; music as
    the main focus). Our videos are animated/text-based quiz content with an AI voiceover
    — non-realistic content, for which disclosure is explicitly **not** required.
    "Disclosing AI content won't limit a video's audience or impact its eligibility to
    earn money." If YouTube auto-applies a label, accept it and record it. **Do not copy
    the TikTok choice onto YouTube** — on TikTok the AI label is turned ON for every
    video; on YouTube the honest answer for our non-realistic content is "No".
    ([OFFICIAL] Help, "Disclosing use of altered or synthetic content"; [INFERENCE] the
    "No" answer for our videos.)

### Specs

17. **Our masters already fit.** Shorts: up to **3 minutes** (since 15 Oct 2024), square
    or vertical, max upload resolution **1080p**, MP4/H.264+AAC. Our videos are 720×1280,
    90–147 s, H.264+AAC, no third-party music — **no re-encode needed**. 720p is accepted
    (1080p is the max, not a requirement). For future renders, 1080×1920 is the better
    master — a recommendation, not a blocker. No official minimum length exists.
    ([OFFICIAL] Help, "Upload YouTube Shorts", "Shorts: Upload videos up to 3 minutes
    long".)
18. **Copyright claims block Shorts over 1 minute — globally.** "Any Short over 1 minute
    with an active copyright claim of any type (including a manual claim) is blocked
    globally" — not playable, not recommended, not monetization-eligible; no channel
    penalty; unblocks when the claim is resolved. A secondary claims a 24 Sep 2026 change
    to "playable" — the live Help page still says blocked, and the Help page wins.
    **Irrelevant to the factory** (no third-party music or footage). ([OFFICIAL] Help,
    "Upload YouTube Shorts".)

### Originality and monetization (context, not the goal)

19. **Cross-posting our own content is not "reused content".** The reused-content policy
    targets other creators' work and content already on YouTube. Our videos are original
    creations. **But** the near-identical template sits near the "generic or repetitive /
    looks like it's made with a template" line for **YPP review later** — a monetization
    risk, not a distribution risk. The Oct 1, 2026 Shorts-feed update (prioritize original
    content, reduce reach of re-uploads of other creators' videos) is a recommendation
    change, not a monetization rule — do not conflate them. ([OFFICIAL] Help, "YouTube
    channel monetization policies"; [OFFICIAL-2ND] TeamYouTube, "Prioritizing original
    content on Shorts", 1 Oct 2026.)
20. **YPP thresholds — current and 2027.** Current: 1,000 subs + 4,000 qualified watch
    hours (12 mo) OR 1,000 subs + 10M qualified Shorts views (90 days). **From 1 Feb
    2027, new applicants: 1,000 subs + 8,000 hours (365 days) OR 20M qualified Shorts
    views (90 days)**; Shorts Creator Pool earnings in a month then need 10M qualified
    Shorts views over the trailing 90 days; "active channel" = 1,000 hours in 365 days,
    OR 1M Shorts views in 90 days, OR 2 long-form / 5 Shorts per 90 days. YPP is months
    away; do not let these numbers shape any video decision. ([OFFICIAL] Help, "YouTube
    Partner Program overview & eligibility" and "Changes to the YouTube Partner Program".)

### The cross-platform experiment

21. **The experiment's logic (the whole point of this module).** Same master file, same
    day, both platforms; minimum **3 paired videos** before any platform judgement. The
    decision table (report §11.2): YouTube distribution + TikTok zero = strong evidence
    the problem is TikTok-side (not which mechanism); YouTube sampled-and-rejected =
    evidence about the content/hook; YouTube never sampled (Shown in feed = 0) + TikTok
    zero = **inconclusive, not a failure** — a new YouTube channel also starts cold.
    Judge only on the **R5 read (7 days, daily/stable numbers)**; R1/R2 are Realtime gate
    checks only. Record every confound (publish times and lag, channel/account age,
    subs/followers at publish, EXP number and SHA, verification status, upload route,
    any claim or notice). ([INFERENCE] from the official metrics in rules 1 and 4 and
    the factory's standing one-video-never-decides rule.)
22. **Never read a YouTube zero as "the video failed" without "Shown in feed".** On
    YouTube a zero is diagnosable; on TikTok it is not (impressions gated behind 100
    views). That asymmetry is why this experiment can answer a question the TikTok data
    cannot. ([INFERENCE] — the module's central methodological rule.)

---

## Hypotheses (queued, not yet tested)

- **H-YT-1 — The gate test.** If a paired Short shows "Shown in feed" > 0 and engaged
  views > 0 while its TikTok twin stays at 0% For You, the TikTok-side diagnosis
  strengthens decisively. (Falsifier: Shown in feed = 0 on all 3 paired Shorts — the
  test is inconclusive, not a failure of the video.)
- **H-YT-2 — The hook test.** If a paired Short shows "Shown in feed" > 0 with
  chose-to-view ≈ 0% on ≥ 2 of 3, the hook/content is the problem on both platforms,
  and the next work is M2/HOOKS, not the platform.
- **H-YT-3 — The cadence question.** Mirroring the TikTok 3/day cadence on YouTube
  produces no distribution penalty (YouTube publishes no cadence rule). (Falsifier:
  YouTube distribution is systematically worse on days with 3 uploads than on days
  with 1 — confounded by channel age; treat as weak evidence only.)
- **H-YT-4 — The thumbnail question.** Once phone verification is possible, custom
  thumbnails (frame-0 title card at 2160×3840) improve channel-page/shelf/search
  discovery but do not change feed performance (the feed autoplays; no thumbnail is
  shown). (Falsifier: a measurable feed change after custom thumbnails are added —
  would contradict the autoplay model.)

## Open questions (carried from the report §12)

- Q1: Do uploaded subtitle files (SRT) add any discoverability for Shorts? (Verify in
  Studio at first upload.)
- Q2: Is the mobile custom-thumbnail expansion (23 Nov 2026) reflected in the Help page
  yet?
- Q3: Copyright-claim rule conflict (Help page "blocked globally" vs secondary "playable"
  since 24 Sep 2026) — irrelevant to the factory, re-check only if a claim ever appears.
- Q4: Handle change rules (twice in 14 days, 14-day redirect) — verify on the handles
  Help page at creation.
- Q5: Exact "engaged view" threshold — not published; never quote a number.
- Q6: The 45% Shorts Creator Pool share — OFFICIAL-2ND; verify from the Sept 2022
  announcement before citing as OFFICIAL.
