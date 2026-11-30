# Publishing ledger — every produced video on every platform

STRICT CONDITION (Mohamed's order, permanent, standalone): every video
produced is published on ALL platforms, full stop. A platform with an open
problem is the only exception — and when its problem is solved, publishing
to it RESUMES including the backlog.

How this ledger is used: at the start of every loop run, read this file
FIRST. If any produced video is missing from a WORKING platform, publishing
it is that run's step — before anything else. A gap on a BROKEN platform is
recorded as BLOCKED, not as a step; when the platform is fixed, its backlog
goes out. Never mark a video as published on a platform without the live
URL/ID seen on that platform. Never invent a status.

Symbols: ✓ = published (URL/ID verified) · ⏳ = publish in progress ·
✗ BLOCKED = platform has an open problem (reason in Notes) · ✗ MISSING =
no platform problem — this is a violation, publish it now.

## Broken platforms (exceptions — resume when fixed)

- Instagram @thequizteaser: HIDDEN — human-confirmation request, owner-only,
  deadline ~2027-05-28. No Instagram publishing until Mohamed confirms it
  himself.
- Dailymotion: playback BROKEN — videos do not play at all; ticket #4682804
  open. Uploads suspended until a test video plays.

## Videos

| Video | TikTok | YouTube | Facebook | Instagram | Dailymotion | Notes |
|---|---|---|---|---|---|---|
| EXP-019 Two Truths r1 | ✓ 7712925830590205207 | ✓ UXPYQilfjMc | ✓ reel 1221875537022553 | ✗ BLOCKED (hidden) | ✗ BLOCKED (xc0ngpu private, unplayable) | Instagram Reel never posted; goes out when Instagram is confirmed |
| EXP-020 Synonyms r1 | ✓ 7713019135738907926 | ✓ gRV-BoTXk28 | ✓ reel 1128217726495420 | ✓ DgThPBfvcLu | ✗ BLOCKED (xc0nf6a private, unplayable) | |
| EXP-021 Trivia r8 | ✓ 7713378829582142742 | ✓ sS5jTjFvBIs | ✓ reel 1808206217134148 | ✓ DgTi5RsN3NV | ✗ BLOCKED (suspended) | |
| EXP-022 Trivia r9 | ✓ 7713497499562003734 | ✓ x7JsQ9d26GU | ✓ reel 1752432696306900 (published 2026-11-30 ~00:57 UTC, native, AI label ON, Public, caption verbatim from TikTok) | ✗ BLOCKED (hidden) | ✗ BLOCKED (suspended) | Facebook Reel is Nov 30's one Reel |
| EXP-023 Trivia r10 | ✓ [7713768834657684758](https://www.tiktok.com/@thequizteaser/video/7713768834657684758) | ✓ [LuXj-66jjcE](https://youtube.com/shorts/LuXj-66jjcE) | ✓ [1794482539347521](https://www.facebook.com/reel/1794482539347521) | ✗ BLOCKED (hidden) | ✗ BLOCKED (suspended) | Produced 2026-11-30 ~01:20 UTC: prototype-11/trivia-quiz-round-10.mp4, SHA 961a8ef4…, 111.07 s, 7 questions; TikTok published 01:23 UTC (Public, AI label ON, "Content under review" at check, 0/0/0); YouTube published 01:26 UTC (Public, SRT captions, custom thumbnail, AI survey No; third-party AI-training box did not appear in the upload flow); Facebook published 01:24 UTC via Business Suite (Share now, caption verbatim, AI label added after publishing via the Reel's Edit screen — "AI content" badge visible) |

Last updated: 2026-11-30 ~01:12 UTC.
