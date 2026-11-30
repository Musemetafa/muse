# Dailymotion support message — DRAFT (do not send yet)

**Status:** DRAFT prepared 2026-11-28 ~15:35 UTC by the proactivity research run.
**Send only if** the 19:45 UTC run re-checks the three test videos (xc0s0je, xc0s4h2, xc0s8qi)
and they still fail to play. If any test video plays, this draft is void — update it, do not send it.
**Route:** Dailymotion Help Center — https://faq.dailymotion.com/hc/en-us — signed in as
TheQuizTeaser, via the "Contact us / Submit a request" form. Caveat: a logged-out text fetch
of the Help Center homepage (2026-11-28 15:30 UTC) shows the category list but no visible
contact button, so the signed-in run must confirm the exact form path; no direct support
email address was verified — do not use any address from secondary blogs.
**Language:** English. **Account:** TheQuizTeaser — https://www.dailymotion.com/user/TheQuizTeaser —
US account, Partner Program terms (NVP) accepted 2026-11-28, videos show the "Monetized" tag.

---

## Message to send (subject + body)

**Subject:** All newly uploaded videos fail to play — "Playback error" on every video on channel TheQuizTeaser

Hello Dailymotion Support,

Every video uploaded to my channel **TheQuizTeaser** fails to play, on both the public
video page and the Studio preview, as the channel owner. The player shows:

> "Playback error / Please check your internet connection"

My internet connection is fine: other channels' videos play normally in the same browser
at the same time (for example, beIN SPORTS video xc0rijm played normally on 2026-11-28
~13:50 UTC).

**Affected videos (all Private, none published):**

| Video | ID | Latest check (UTC 2026-11-28) | Report IDs from the error |
|---|---|---|---|
| EXP-020 "Can You Find the Synonym?" (2:14) | xc0nf6a | 13:46–13:51, still failing | public 1k8h6gnis5276fda4a7; Studio 1k8h6jru29fbe592aab |
| EXP-019 "Two Truths and a Lie" (2:27) | xc0ngpu | 13:46–13:51, still failing | public 1k8h6hmt40dbd4d5ad7; Studio 1k8h6l1co48a62b56dd |
| TEST 1 — identical re-upload of the EXP-020 file | xc0s0je | 14:09–14:10, still failing | Studio 1k8h79fji039d4113c8; public 1k8h7rvki82b8e569e5, 1k8h7sla104386448ab |
| TEST 2 — same video, audio re-encoded to AAC-LC 48 kHz stereo 128 kbps | xc0s4h2 | 14:26–14:28, still failing | Studio 1k8h87p12fa9d7638bd; public 1k8h8rr3h0968fbd641, 1k8h8sucjda279a49d9 |
| TEST 3 — trivial 10-second test-pattern clip, no AI content, AI label OFF | xc0s8qi | 14:45–14:46, still failing | Studio 1k8h99kls167ca4a39c; public 1k8h9tbj5a7e9d02b6b, 1k8h9u5uhed30bc504a |

**Timeline:** the first two videos were uploaded 2026-11-28 ~02:11 UTC and have never
played — checked minutes after upload (02:16–02:22), at ~5.5 hours (07:50), and at
~11.5 hours (13:46–13:51). The three diagnostic test videos were uploaded 13:59, ~14:13
and ~14:30 UTC and failed within 10–12 minutes of saving.

**What I have already ruled out:**

- Not a one-off upload failure: the identical file re-uploaded as TEST 1 fails identically.
- Not the audio: TEST 2 uses standard AAC-LC 48 kHz stereo 128 kbps and fails identically.
- Not my files at all: TEST 3 is a 10-second generated test pattern (1280×720, H.264,
  AAC 48 kHz stereo, AI label OFF) and fails exactly the same way. Any new video on
  this channel fails.
- Not the file format: the same master files decode cleanly end to end (zero ffmpeg
  errors; H.264 High L3.1, 720×1280, 30 fps, yuv420p, +faststart) and play normally on
  TikTok and YouTube.
- Not "still encoding": 11.5 hours for a 2-minute video, with durations and thumbnails
  correctly generated, and Studio shows no processing status, no error and no warning
  anywhere on these videos.

**My question:** is there an account- or channel-level restriction or onboarding hold on
this channel that blocks playback of new uploads? The uploads began shortly after I
accepted the Partner Program terms (2026-11-28 ~01:42 UTC) — please check whether that,
or a payment-details step, is gating playback. The videos are Private test uploads; please
do not delete anything — I only need the playback failure investigated and fixed.

Thank you,
TheQuizTeaser (account email on file)

---

## Evidence sources (for the factory run, not for support)

- `research/dailymotion-checklist-2026-11-28.md` — Part D playback-failure note (TEST 1/2/3 outcomes)
- `factory/EXPERIMENT_LOG.md` — 2026-11-28 entries 13:46–14:46 UTC (full Report IDs)
- `STATE.md` — 2026-11-28 ~14:46 UTC entry (decision: schedules cancelled, re-check at 19:45)
- Help Center route checked 2026-11-28 15:30 UTC: https://faq.dailymotion.com/hc/en-us
  (logged-out fetch; signed-in form path still to be confirmed by the sending run)
