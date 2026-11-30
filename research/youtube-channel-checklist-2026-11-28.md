# YouTube Channel Creation + First Shorts — Checklists

**Date:** 2026-11-28
**Evidence:** `research/youtube-seo-2026-11-28.md` (full report) and
`research/youtube-seo-module-draft-2026-11-28.md` (Module 13 draft).
**Scope:** Research only — no account, channel, or video has been created. These checklists
are the execution plan for the parent agent / live-browser step that follows the research.

> **Read first:** §3.8 of the report — **phone verification is a known blocker**.
> The channel can be created and Shorts uploaded without it, but custom thumbnails,
> related-video links, and pinned comments are unavailable until it (and channel history)
> unlocks Intermediate/Advanced access. Do not borrow or fake a phone number.

---

## Part A — Channel creation checklist

Do these in order. Tick each box only after the step is confirmed in Studio.

### A1. Account

- [ ] **Sign in to YouTube with the factory Gmail** (the account the owner designated).
  Do not create a new Google account for this; do not use a personal account.
- [ ] **Choose a Brand Account.** Path: profile picture → **Settings** → **Account** →
  **"Add or manage your channel(s)"** → **"Create a new channel"** → this creates a new
  Brand Account. (A personal channel is the alternative; Brand Account is the factory's
  choice because it separates the channel identity from the Google Account and allows
  multiple managers later.)

### A2. Identity — exact values

- [ ] **Channel name:** `The Quiz Teaser` (same as TikTok).
- [ ] **Handle:** `@TheQuizTeaser` (same as TikTok).
  - Check availability at creation. If taken, **stop and record the alternatives** —
    do not guess a fallback handle now.
  - Handle rules: 3–30 chars; letters, numbers, `_`, `-`, `.`; cannot start/end with a
    separator; cannot resemble a URL or phone number. Change limit: twice in any
    14-day period; old handle URL redirects for 14 days, then is released.
- [ ] **Profile picture:** upload `factory/brand/tiktok-profile-picture.png` (white
  question mark + glowing yellow lightbulb on vivid violet, 1600×1600).
  Spec: JPG/GIF/BMP/PNG (no animated GIFs), ≤ 15 MB, renders at 98×98 px.
- [ ] **Banner:** produce first (does not exist yet), then upload.
  - Design at **2560×1440 px**, ≤ 6 MB, 16:9, no shadows/borders/frames.
  - Keep **all text/logos inside the central safe area: 1546×423 px** at 2560 scale
    (official: 1235×338 px at the 2048×1152 minimum).
  - Content: same violet identity as the profile picture; "THE QUIZ TEASER" +
    tagline "Daily quizzes & riddles — beat the timer", centred in the safe area.
  - Note: TV shows the full banner; desktop/mobile show a middle strip — that is
    why the safe area matters.

### A3. Profile (Studio → Customization → Profile)

- [ ] **Description** — paste exactly (274 characters; limit 1,000; first line 91
  characters, inside the ~100–150-character search snippet):

  > Daily quiz questions, riddles and brain teasers. Beat the timer — can you solve them all? 🧠
  >
  > New Shorts every day: general knowledge quizzes, riddles, synonyms, and Two Truths and a Lie. Play along, drop your score in the comments, and come back tomorrow for the next round.

- [ ] **Links** (up to 14 on the Home tab; the first is prominent near Subscribe):
  add the TikTok profile link first (`https://www.tiktok.com/@TheQuizTeaser`),
  then any other factory links. Record exactly which links were added.
- [ ] **Contact email** for business enquiries: leave blank unless the owner directs
  otherwise (do not publish a personal address).
- [ ] **Pronouns:** leave blank. **Translations:** none for now.

### A4. Channel settings (Studio → Settings → Channel → Basic info)

- [ ] **Country of residence:** set truthfully to the account's country. **Do not fake
  a location.** Record the value chosen. (YouTube publishes no rule that channel
  country drives Shorts distribution; do not use it as a lever.)
- [ ] **Channel keywords** (500 characters total — weak signal, fill once and leave):
  `quiz, trivia, riddles, brain teaser, general knowledge, synonyms, two truths and a lie`
- [ ] **Language:** English (United States) — the audience is the US.

### A5. Upload defaults (Studio → Settings → Upload defaults)

Set once; they apply **only to browser uploads** (youtube.com/upload).

- [ ] **Visibility:** **Unlisted** (the safety net — upload, finish metadata, check,
  then publish).
- [ ] **Title:** leave blank (unique per video).
- [ ] **Description:** the fixed tail only — never a full copied description:
  `New Shorts every day — play along and drop your score in the comments! 🧠 #Quiz #Trivia #Riddles #BrainTeaser #QuizTime`
- [ ] **Tags:** `quiz, trivia, riddles, brain teaser, general knowledge`
- [ ] **Video language:** English (United States).
- [ ] **Category:** Entertainment.
- [ ] **Licence:** Standard YouTube Licence.
- [ ] **Comments:** on. **Subscriber-feed notification:** on.

### A6. Verification — record, don't force

- [ ] **Record the tier:** Standard at launch (channel created, no phone verification).
- [ ] **Phone verification (Intermediate):** BLOCKED — needs the owner's phone
  (SMS/voice code). Do not attempt it without the owner. When it becomes possible:
  Studio → Settings → Channel → Feature eligibility → "Features that require phone
  verification" → Verify phone number. This unlocks custom thumbnails, live streaming,
  videos > 15 min, copyright-claim appeals.
- [ ] **Advanced features** (pin comments, clickable links in long-form descriptions,
  Content ID appeals, related-video on Shorts, A/B thumbnail testing, YPP application):
  need phone verification + sufficient channel history, or an ID/video verification
  offered by YouTube. Unavailable at launch. Record as blocked.
- [ ] **Verification badge (grey checkmark):** needs 100,000 subscribers; unlocks no
  features. Not applicable. Do not confuse it with phone verification.

### A7. Before the first upload — the channel is "fully set up" when:

- [ ] Name, handle, description, profile picture, banner, links, country, language,
  channel keywords, and upload defaults are all filled (A2–A5 above).
- [ ] Verification tier recorded (A6).
- [ ] A screenshot of the channel page is saved as evidence (public view + Studio
  Customization view).

---

## Part B — First Shorts posting checklist

Use for each of the first 3 paired videos (the experiment needs ≥ 3 before any platform
judgement). The paired video is the **same master file** as the TikTok EXP video — same
SHA, no re-encode.

### B1. Before uploading

- [ ] **Confirm the master file:** 720×1280, 90–147 s, H.264+AAC, ≤ 3 minutes, vertical.
  Record the SHA and the TikTok EXP number it pairs with.
- [ ] **Confirm the title and description text** (same topic phrase as the TikTok
  twin, adapted only to YouTube's field rules):
  - **Title:** ≤ 100 characters, topic phrase first, under ~60 characters where
    possible. Example: `Can You Find the Synonym? | Quiz Challenge` (42 chars).
    Use the same wording as the on-screen title card.
  - **Description:** 150–300 characters. Line 1 = the topic phrase in a natural
    sentence. Line 2 = the score prompt. End with 3–5 topic hashtags
    (`#Quiz #Trivia #Riddles #BrainTeaser #QuizTime`). Never #Shorts (not required),
    never #fyp/#foryou/#viral.
- [ ] **Record the planned publish time (UTC)** and the TikTok publish time for the
  same video — post the same day, as close in time as possible, and record the lag.

### B2. Upload flow (browser — so the upload defaults apply)

- [ ] YouTube Studio → **CREATE** → **Upload videos** → select the file.
  (Up to 15 short videos at a time; this checklist is one at a time.)
- [ ] **Details tab:**
  - [ ] Title (from B1).
  - [ ] Description (from B1).
  - [ ] Thumbnail: **auto-selected frame** at launch (no phone verification — see
    Part A, A6). Verify the auto thumbnail is the frame-0 title card. If it is not,
    record what it shows. (Custom thumbnails: Studio → Content → Shorts tab →
    click the Short → below "Thumbnail" → Upload file — only after verification.)
  - [ ] Playlist: add to the series playlist (create it first if needed: "Quiz
    Shorts", "Riddles", "Two Truths and a Lie", "Synonyms").
  - [ ] **Audience: "No, it's not made for kids."** (COPPA — a legal setting. Record it.)
  - [ ] **'AI use' survey: answer "No".** (Our content is animated/non-realistic;
    disclosure is not required for it. Record the answer. If YouTube auto-applies a
    label, accept it and record it.)
  - [ ] Video language: English (United States). Category: Entertainment.
  - [ ] Tags: `quiz, trivia, riddles, brain teaser, general knowledge` (500-char
    field; tags play a minimal role — do not spend time optimising them).
  - [ ] **Do NOT add end screens or cards** — they do not render in the Shorts feed.
  - [ ] Subtitles: YouTube auto-generates captions; our burned-in captions are
    already in the video. (Whether an uploaded SRT adds discoverability is
    UNVERIFIED — verify in Studio at first upload and record the answer.)
- [ ] **Visibility tab:** the upload default is Unlisted. Check the metadata once
  more, then set **Public** (or Schedule, if the paired TikTok post is scheduled —
  record the choice). Record the exact publish time (UTC).
- [ ] **After publishing:** if Advanced access is available (it is not at launch),
  add a **Related Video** (Studio → Content → click the Short → Related Video →
  select one of your own videos/Shorts) and **pin the score-prompt comment**.
  At launch both are blocked — record "blocked (Advanced access)" and move on.

### B3. Post-publish verification (within 1 hour)

- [ ] The Short plays publicly (open its URL in a fresh session).
- [ ] The title, description, and hashtags are exactly as written in B1.
- [ ] No Content ID claim, no "not suitable" notice, no strike or warning. (Any
  claim on a Short over 1 minute blocks it globally — our videos carry no
  third-party music or footage, so none is expected. Record "none" explicitly.)
- [ ] The Short appears on the channel page and in its series playlist.
- [ ] Record the public URL and the video ID.

---

## Part C — Measurement log (one row per paired video)

Read at fixed times. **Judge only on R5 (7 days, daily/stable numbers); R1/R2 are
Realtime gate checks only.**

| Read | When | YouTube: Shown in feed | YouTube: chose-to-view % | YouTube: Views (public) | YouTube: Engaged views (Adv. Mode) | YouTube: Avg view duration | YouTube: Avg % viewed | YouTube: Likes / Comments / Shares | YouTube: Subs gained | TikTok: Views | TikTok: For You % | Notes / confounds |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 | +1 h | | | | | | | | | | | |
| R2 | +7 h | | | | | | | | | | | |
| R3 | +24 h | | | | | | | | | | | |
| R4 | +72 h | | | | | | | | | | | |
| R5 | +7 days | | | | | | | | | | | |

**Confounds to record on every row:** publish time (UTC) on each platform and the lag;
channel age (YouTube, days) and account age (TikTok); subs/followers at publish; EXP
number and master SHA; verification status; upload route (browser vs mobile); any claim
or notice.

**How to read the result (report §11.2):**
- YouTube distribution (Shown in feed > 0, engaged views > 0) + TikTok 0% For You →
  **strong evidence the problem is TikTok-side** (not which mechanism).
- YouTube sampled-and-rejected (Shown in feed > 0, chose-to-view ≈ 0%) → **evidence
  about the content/hook**.
- YouTube Shown in feed = 0 + TikTok 0 → **inconclusive, not a failure** (a new
  YouTube channel also starts cold). Do not redesign the format on this evidence.
- **Decision rule after 3 paired videos:** YouTube distribution on ≥ 2 of 3 while
  TikTok stays at 0 → TikTok-side diagnosis strengthens decisively. YouTube Shown in
  feed = 0 on all 3 → inconclusive; consider a 30-day re-read (new channels can take
  weeks to be sampled — no official timeline exists).
