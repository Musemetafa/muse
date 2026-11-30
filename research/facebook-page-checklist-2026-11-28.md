# Facebook Page Creation + First Reels — Checklists

**Date:** 2026-11-28
**Evidence:** `research/facebook-page-2026-11-28.md` (full report).
**Scope:** Research only — no account, Page, or post has been created. These checklists are the execution plan for the parent agent / live-browser step that follows the research.

> **Read first:** §7 of the report — **no Facebook account is linked** (`facebook-cli me` returned `{}`).
> Nothing below can run through the connector until the owner links a personal Facebook account.
> And §3: videos over 90 s **cannot** go through the API/connector — they need the native route.

---

## Part A — Account first (owner-only)

- [ ] **Link a personal Facebook account to Muse.** The owner signs in / creates the account (a personal profile is a personal identity — owner-only). A Gmail address works as the account email; the factory Gmail (t90194107@gmail.com) is available if the owner wants the Facebook account on it. Do not create a second profile for the brand — Meta's one-account rule forbids it.
- [ ] **Verify the link:** run `facebook-cli me` — it must return the owner's name and `fb_user_id`, not `{}`.
- [ ] **Accept professional consent** if a Page command returns `PROFESSIONAL_CONSENT_REQUIRED` (Meta Business Manager consent card, foreground run only).

## Part B — Page creation checklist (browser — the connector cannot create a Page)

Do these in order. Tick each box only after the step is confirmed in Facebook.

### B1. Create

- [ ] **Sign in to Facebook** as the owner (facebook.com).
- [ ] **Pages → Create Page** (or facebook.com/pages/create).
- [ ] **Select Public Page → Next → Get Started.** If creation asks **Company vs Creator**, choose **Creator**.
- [ ] **Page name:** `The Quiz Teaser` (same as TikTok/YouTube).
- [ ] **Category:** search and pick **Digital Creator** as the primary category. If it is not offered, pick **Video Creator**; if neither appears, pick the closest accurate creator category and record exactly which one. (Up to 3 categories are allowed — add at most one more only if it is accurate, e.g. Entertainment.)
- [ ] **Bio (optional at creation — fill it now):** adapt the YouTube description, one line:
  `Daily quiz questions, riddles and brain teasers. Beat the timer — can you solve them all? 🧠`
- [ ] Click **Create Page**.

### B2. Identity — exact values

- [ ] **Profile picture:** upload `factory/brand/tiktok-profile-picture.png` (white question mark + glowing yellow lightbulb on vivid violet, 1600×1600; Facebook shows it as a 320×320 circle, 176 px desktop / 196 px phone).
- [ ] **Cover photo: DO NOT reuse the YouTube banner as-is.** The YouTube banner is 2560×1440 (16:9); a Facebook Page cover is **851×315 px** (min 400×150, sRGB JPG under 100 KB), shown 16:9 on desktop and 2.4:1 on phones, with the profile picture overlapping the bottom left (~40 px on phones). Produce an 851×315 adaptation first (same violet identity, "THE QUIZ TEASER" + tagline centred in the middle band) and upload that. Record the file used.
- [ ] **Username:** try `TheQuizTeaser` (facebook.com/TheQuizTeaser; 5+ chars, letters/numbers/periods only). If Facebook says a new Page cannot have one yet, record the exact message and retry in a few days — do not guess a fallback. (The dead 25-like rule does NOT apply.)
- [ ] **Action button:** set **Learn More** → `https://www.tiktok.com/@TheQuizTeaser` (cross-links the TikTok account, as the YouTube channel does). If Learn More is not offered, pick the closest equivalent and record it.
- [ ] **Contact details / location / hours:** leave blank unless the owner directs otherwise (do not publish a personal address or phone). Contact email: leave blank.
- [ ] **WhatsApp:** Skip.
- [ ] **Invite friends / notification settings:** skip for now (0-follower Page); click **Done**.

### B3. Settings (Page → Settings)

- [ ] **Visibility:** Public (the Page must be published, not in draft).
- [ ] **About:** bio, category, and links as in B1–B2; record exactly what is shown.
- [ ] **Messaging:** leave on (default) — visitors can message the Page; record the setting.
- [ ] **Second admin:** NOT now — the owner is the only admin until he names a second one. Record that access is owner-only.
- [ ] **Business Suite:** confirm the Page appears in Meta Business Suite (business.facebook.com) under the owner's portfolio. (Pages live there automatically; record if it does not appear.)
- [ ] **Monetization interest form (optional, after 30 days):** Professional dashboard → Monetization → submit the Content Monetization interest form. It is not an application and guarantees nothing. Do not do this before the Page is 30 days old.

### B4. Before the first Reel — the Page is "fully set up" when:

- [ ] Name, category, bio, profile picture, cover, username attempt, action button, and visibility are all filled (B1–B3 above).
- [ ] A screenshot of the public Page is saved as evidence.
- [ ] The Page ID is recorded (from `facebook-cli pages list`).

---

## Part C — Per-Reel posting checklist

Use for each video. The Reel is the **same master file** as the TikTok/YouTube twin — same SHA, no re-encode. First three Reels, in order: **EXP-020 synonyms** (completes the triple — TikTok + YouTube already live), **EXP-019 Two Truths** (2026-11-29 09:00 UTC, synchronized with its YouTube slot), then the YouTube schedule order (newest first, 2/day, 09:00 + 17:00 UTC) — see `research/youtube-old-videos-schedule-2026-11-28.md`.

### C1. Before posting — route decision (do this FIRST, it decides everything else)

- [ ] **Check the duration.** If **≤ 90 s**, either route works. If **> 90 s**, use **Route 2 (native) only** — Route 1 will be rejected with error 1363128.
- [ ] **Confirm the master file:** 720×1280, H.264+AAC, 30 fps, same SHA as the TikTok/YouTube twin. Record the SHA and the EXP number.
- [ ] **Confirm the caption** (Facebook form — adapted from the TikTok twin):
  - **Line 1 = the hook, inside the first ~125 characters** (mobile fold). Topic phrase first, in a natural sentence.
  - **Line 2 = the score prompt** ("Drop your score in the comments!").
  - **End with 1–3 topic hashtags only** (Facebook convention — cut the 5-tag TikTok block). Never #Shorts, #fyp, #foryou, #viral, or any TikTok-only tag.
  - Total well under the 1,024-character connector cap and the reported 2,200-character Reels cap.
  - Example (synonyms, 178 chars): `Can you find the synonym? Ten words, ten chances — beat the timer and test your English vocabulary. How many can you get? Drop your score in the comments! 🧠 #Synonyms #Quiz #Vocabulary`
- [ ] **Record the planned publish time (UTC)** and the TikTok + YouTube publish times for the same video — post the same day, as close in time as possible, and record the lag on all three.

### C2. Route 1 — Connector / API (≤ 90 s ONLY)

- [ ] **Draft first:** `facebook-cli pages drafts create --page-id <id> --text '<exact caption>' --file <master mp4>` — one MP4 only, so it publishes as a Reel.
- [ ] **Review the draft** (`pages drafts show`) — caption exact, one video attached.
- [ ] **Publish or schedule:** `pages drafts publish --page-id <id> --draft-id <id> --privacy PUBLIC [--scheduled-publish-time <Unix seconds>]` — 10 minutes to 29 days ahead. Or `pages posts create` with the same arguments to publish/schedule directly.
- [ ] **AI label:** the connector exposes no AI-label flag in its guides. After publishing, check the live Reel: if no AI label is visible, apply it via Business Suite / facebook.com (see C3 note) and record how. **Do not publish a Reel with the voiceover and no label.**
- [ ] **Thumbnail:** the connector exposes no thumbnail choice — the auto frame is used. Record which frame Facebook picked (frame-0 title card is the target; if it picked an answer frame, fix it via Business Suite and record that).
- [ ] **Confirm the outcome:** only `state: published` confirms publication; `scheduled` means pending. Show the returned `post_url`.

### C3. Route 2 — Native (any length; REQUIRED over 90 s)

- [ ] **First upload is a live test of the 90-second question:** upload a > 90 s video in Business Suite and record whether the composer accepts it. If it rejects or trims it, stop, record the exact message, and post that Reel from facebook.com / the Facebook app instead (no length limit there) — and record which route worked.
- [ ] **Business Suite:** open business.facebook.com → **Create reel** → Post to: the Page → **Add video** → write the caption (C1 form) → pick the thumbnail (frame-0 title card) → **Next** → **Share now** or **Schedule** (20 minutes to 29 days ahead) → **Schedule**.
- [ ] **AI label: ON — required.** Meta's rule names "a reel narrated with a realistic AI-generated voiceover" as content that requires a label, and our Kokoro voiceover is exactly that. Set the label in the composer (or confirm Facebook applied it) and record it. There may be penalties for sharing without a required label.
- [ ] **Audience:** Public. **No end screens/cards** (they do not exist for Reels).
- [ ] **After publishing:** if the Reel was scheduled, confirm it published at the scheduled time (Content → Posts & reels → Scheduled → Published).

### C4. Post-publish verification (within 1 hour)

- [ ] The Reel plays publicly (open its URL in a fresh session).
- [ ] The caption is exactly as written in C1, and the AI label is visible.
- [ ] No violation notice, no "unoriginal content" flag, no strike or warning. (Any flag goes to Professional dashboard → Account Status; record "none" explicitly.)
- [ ] The Reel appears on the Page and in the Reels tab.
- [ ] Record the public URL, the post ID, and the exact publish time (UTC).

---

## Part D — Measurement log (one row per Reel)

Read at the same times as the TikTok/YouTube twins. **Judge only on R5 (7 days); R1/R2 are gate checks only.**

| Read | When | FB: Views | FB: Reach (unique viewers) | FB: Avg % viewed | FB: Completion rate | FB: Engagement (react+comment+share+save) | FB: Follows gained | FB: Non-follower views % | TikTok: For You % | YouTube: Shown in feed | Notes / confounds |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | +1 h | | | | | | | | | | |
| R2 | +7 h | | | | | | | | | | |
| R3 | +24 h | | | | | | | | | | |
| R4 | +72 h | | | | | | | | | | |
| R5 | +7 days | | | | | | | | | | |

**Read the numbers with the connector:** `pages posts get --page-id <id> --post-ids <id> --fields views,unique_viewers,video_average_percentage_viewed,video_completion_rate,engagements,saves,net_follows,views_by_follower_status,video_retention_graph` (or `pages posts list` for the window). **Confounds on every row:** publish time (UTC) on each of the three platforms and the lags; Page age (days) and followers at publish; EXP number and master SHA; posting route (connector / Business Suite / native app); AI-label state; any flag or notice.

**How to read the result (report §5):**
- Facebook Reach > 0 with a rising **non-follower share** + TikTok 0% For You → **distribution exists on Facebook; the problem is TikTok-side**.
- Facebook Reach ≈ 0 (only the Page owner / a handful of views) + TikTok 0 + YouTube Shown in feed = 0 → **inconclusive, not a failure** (a new Page also starts cold). Do not redesign the format on this evidence.
- Facebook sampled-and-rejected (Reach > 0, avg % viewed very low, completion ≈ 0%) → **evidence about the content/hook**.
- **Decision rule after 3 triple-posted videos:** distribution on ≥ 2 of 3 platforms while TikTok stays at 0 → TikTok-side diagnosis strengthens decisively.

---

## Part E — Open blockers (what each needs)

| # | Blocker | Status | What it needs |
|---|---|---|---|
| 1 | **No Facebook account linked** (`facebook-cli me` = `{}`) | BLOCKS EVERYTHING through the connector | Owner links (or creates) a personal Facebook account; then `facebook-cli me` must return name + ID. Owner-only — a personal profile is a personal identity. |
| 2 | **Page does not exist** | Blocks all posting | Create via browser/UI as in Part B. The connector has no Page-creation command. Needs blocker 1 first. |
| 3 | **90-second API cap** (videos > 90 s cannot use Route 1) | Blocks connector posting for most videos | Test at first upload (C3). Fallback is native posting. No owner action. |
| 4 | **Business Suite 90 s question** (does its composer cap Reels at 90 s?) | UNRESOLVED | Test live with a > 90 s video at the first Route 2 upload; record the exact result. No owner action. |
| 5 | **AI label** (required — realistic AI voiceover) | Must be set on every Reel | Verify where the toggle lives in Business Suite / the composer at first upload; verify whether the connector passes `is_ai_generated`. No owner action. |
| 6 | **Username may be delayed** for a new Page | Cosmetic | Try `TheQuizTeaser` at creation; retry after a few days if refused. No owner action. |
| 7 | **Cover art** (YouTube banner is the wrong shape) | Blocks a finished-looking Page | Produce an 851×315 adaptation before creation. No owner action. |
| 8 | **Creator Fast Track trade-off** (posting Reels now disqualifies the Page from Fast Track later) | Note, not a blocker | Fast Track needs 20,000+ followers on another platform first — distant. Do not delay posting for it. No owner action. |
| 9 | **Monetization is invite-only** (no threshold to chase) | Later | Submit the interest form after the Page is 30 days old. No owner action now. |
