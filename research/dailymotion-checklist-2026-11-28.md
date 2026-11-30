# Dailymotion checklist — The Quiz Teaser

**Date:** 2026-11-28
**Companion research:** `dailymotion-2026-11-28.md`

---

## VERDICT — RECOMMEND OPENING THE ACCOUNT

**Yes, open it.** Free account, no phone verification at sign-up, our 90–147 s vertical masters fit natively (MP4/H.264+AAC, 2 h cap, 9:16 supported), scheduling exists natively, AI-label toggle exists, and the official Premium Creator route (50/50 share, ≥3 videos, US eligible) is the lowest verified monetization bar of any platform we use. It adds a third leg to the owner's "same videos on all platforms, test which is best" test at near-zero cost.

**Four conditions (from the research):**

1. Do NOT quote the 70/30 split or the 1,000-view auto-monetization threshold as fact — both come from a single secondary source and are contradicted by other secondaries. Verify the real Partner terms, share, and threshold in Studio / Partner HQ at creation and record them.
2. Upload natively by hand in the browser — **never by automation**. Dailymotion's Terms prohibit bots/automated access without written approval. No Playwright uploads on Dailymotion.
3. AI toggle ON for every video; vary title/description per platform; max 2 videos/day (matches the YouTube back-catalogue cadence).
4. Treat Dailymotion as a lottery ticket, not a revenue plan. First dollars are months away at best; the $100 payout minimum means small earnings may never pay out.

---

## Part A — Account creation checklist

Create the account in a **browser task** (parent agent arranges it; this subagent cannot run browser tasks). The factory Gmail is `t90194107@gmail.com`.

| # | Step | How | Verify |
|---|---|---|---|
| A1 | Go to dailymotion.com, sign up | **Continue with Google** using the factory Gmail (avoids the 6-digit email code; Google sign-up needs no email verification step). If Google sign-in is not offered, use email sign-up and take the 6-digit code from Gmail (valid 3 hours; confirm within 30 days or the account is permanently deleted). | Signed-in state; account menu shows the account. |
| A2 | Finalize the account | Pick the username **`TheQuizTeaser`** — verify availability at creation. **Username can be changed once every 7 days (verified in Studio 2026-11-28; next change 5 Dec 2026), so get it right the first time.** Fill in first/last name exactly as Google supplies them; **do not invent a person's name**. Accept the Terms of Use. | Username shows as TheQuizTeaser on the channel page. |
| A3 | Channel name | Display name: **The Quiz Teaser** (same brand as TikTok/YouTube). | Public channel page shows "The Quiz Teaser". |
| A4 | Profile picture | Upload `factory/brand/tiktok-profile-picture.png` (white question mark + glowing yellow lightbulb on vivid violet, 1600×1600). Same image as TikTok/YouTube — one brand. | Channel page shows the picture. |
| A5 | Banner / cover image | Upload a channel banner if Studio offers one. **Dimensions not verified — check what Studio asks for at creation and record them here.** A 2560×1440 violet banner (`factory/brand/youtube-banner.png`) exists as a starting point if the size fits; otherwise generate a Dailymotion-sized one from the same design. | Channel page shows the banner. |
| A6 | Bio / description | Use the YouTube bio (same wording, adapted to the character limit Studio shows): "Daily quiz questions & riddles. Beat the timer — can you solve them all? 🧠" — plus a second line if space allows: "New Shorts every day — play along and drop your score in the comments!" | Public channel page shows the bio verbatim. |
| A7 | Content defaults (set once) | Studio → Settings > Account > Preferences → Content defaults: Visibility **Private** (so every upload is scheduled deliberately, never accidentally public); Audience default **No, not made for kids**; Uploads defaults as Studio offers. Note the **"Opt-out from AI training"** toggle — it is documented for accounts outside EU/UK/US; our account is US, so it may not appear. Record what Studio shows. | Defaults saved; re-open the page to confirm they stuck. |
| A8 | Verify Partner Program in Studio | Open Dailymotion Studio → monetization / Partner section (and Partner HQ if offered). **Record the actual revenue share, view threshold, and any application/review step as shown.** Correct the research file (§1b) with the verified figures. Do not apply for Partner/Premium until at least 3 videos are live (Premium Creator requires ≥3 videos + completed profile). | Screenshot or note of the exact terms shown. |
| A9 | Record the channel | Channel URL, channel ID, and creation date in STATE.md (same pattern as the YouTube channel record). | STATE.md updated. |
| A10 | Do NOT do at creation | No Dailymotion Pro (paid Starter $9/mo / Advanced from $84/mo — irrelevant under zero spend). No "Publish to YouTube" link (we publish to YouTube directly). No paid API access. No phone number unless a later monetization step (Tipalti) explicitly requires it — escalate to the owner first. | — |

**Blockers / open items at creation:** (1) Partner share + threshold as actually shown in Studio; (2) channel banner dimensions; (3) what first/last name Google supplies at sign-up; (4) maximum scheduling window (no official number found — test it at the first scheduled upload).

---

## Part B — Per-video upload checklist

**File check first (same master as TikTok/YouTube, no re-encode):** 720×1280, H.264+AAC, 90–147 s, under 4 GB. Verify SHA matches the prototype's recorded SHA (same file as the TikTok/YouTube twin).

| # | Step | How |
|---|---|---|
| B1 | Open Studio | Dailymotion Studio → Media > Video → Upload video. Up to 10 files per batch — but **upload one at a time** for the paired experiment (each video gets its own schedule slot and verification). |
| B2 | Select the file | Select the master MP4. Confirm the upload starts; watch the status badge (queued / uploading / optimizing). If it shows "action needed" or "failed", note the error verbatim and stop. |
| B3 | Title (≤255 chars) | Use the YouTube B1 title form for the same video (topic phrase first, ~<60 chars for mobile) — but **not identical to the YouTube title**: reword slightly per platform (spam-rule caution on repetitive cross-channel posting). Examples from the existing schedule: "Can You Find the Synonym? \| Quiz Challenge". |
| B4 | Description (≤3,000 chars) | Adapt the YouTube B1 description (150–300 chars): line 1 the topic phrase, line 2 the score prompt, then 3–5 topic hashtags at the end. No #Shorts (not a Dailymotion format), no #fyp. Hashtags are weak on Dailymotion but harmless. |
| B5 | Language | **English (United States).** Mandatory field — do not leave it unset. |
| B6 | Made for kids? | **No, not made for kids.** Mandatory field. |
| B7 | Category | Fill the category field if Studio requires it — use **Entertainment** (verify the category list at first upload and record the exact option). |
| B8 | AI-generated toggle | **ON — mandatory for us.** Studio advanced settings → "AI generated" toggle. Our videos have an AI voiceover (explicitly listed by Dailymotion as triggering the label) and code-drawn animation. Record "AI label: ON" in the upload log. |
| B9 | Thumbnail | Check what Studio offers: if a custom thumbnail upload exists, use the title-card frame (same rule as YouTube — never trust the auto pick). If only auto thumbnails exist, pick the title-card frame. Verify on the public video page. |
| B10 | Visibility + scheduling | Set **Private + a public start time** matching the paired schedule (same day as the TikTok/YouTube twin where the slot allows; otherwise the next scheduled Dailymotion slot — max 2/day). **NEVER set an end date** (a video with an end date is deleted 7 days after that date). Record the scheduled time and the maximum window Studio allows. |
| B11 | Publish / save | Save the scheduled video. Confirm it appears in Studio Media with the correct title, scheduled time, and "AI generated" state. |
| B12 | Post-publish verification (after it goes public) | Open the public video page: video plays, title/description exact, AI label visible, thumbnail is the title card, no "not suitable"/strike notice, no Content ID-style claim. Record the video URL + video ID in EXPERIMENT_LOG.md. |
| B13 | Log it | Add the Dailymotion twin to the experiment log (same R1–R5 reads as YouTube: views, watch time, avg % viewed, likes/comments/shares, traffic sources, revenue once eligible). |

---

## Part C — First videos (proposed order)

Start with the two live paired videos, then follow the YouTube back-catalogue schedule (2/day, 09:00 and 17:00 UTC) so Dailymotion slots mirror YouTube's:

1. **EXP-020 — Synonyms round 1** (same master, SHA `a3155a5b…`): first Dailymotion upload — tests the upload flow end-to-end (AI toggle, scheduling, thumbnail).
2. **EXP-019 — Two Truths and a Lie round 1** (SHA `eb690f4b…`): second upload.
3. Then EXP-018 → EXP-001 in the same order as the YouTube schedule (`research/youtube-old-videos-schedule-2026-11-28.md`).

**Do not bulk-upload the whole back catalogue in one day.** Two per day maximum, at the scheduled slots, so the first uploads can be checked for any visibility/monetization flag before the rest go up (spam-rule caution, §5b of the research).

---

## Part D — Measurement log (same R1–R5 as YouTube, weaker on distribution)

Reads: R1 +1 h, R2 +7 h, R3 +24 h, R4 +72 h, R5 +7 days. Judge only on R5 daily/stable numbers.

| Read | When (EXP-020, published to TikTok 2026-11-28 00:53 UTC) | Views | Watch time | Avg % viewed | Likes | Comments | Shares | Traffic sources | Revenue |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Nov 28 18:00 | | | | | | | | |

**PLAYBACK FAILURE — 2026-11-28 (blocks the whole Part D grid):** both first uploads fail to play anywhere (public page AND Studio preview, as owner): EXP-020 xc0nf6a + EXP-019 xc0ngpu show "Playback error / Please check your internet connection" with per-attempt Report IDs; checked 02:16–02:22 UTC (minutes after upload), 07:50 UTC (~5.5 h), 13:46–13:51 UTC (~11.5 h) — never played. A control video (beIN SPORTS xc0rijm) plays in the same browser, so it is specific to our files. Studio shows NO processing status and NO error; durations + thumbnails exist. **Schedules CANCELLED 2026-11-28 13:55–13:56 UTC** (both back to Private, no future date; nothing deleted) — neither video goes public unplayable. Diagnostic re-upload of the identical EXP-020 master as private test video xc0s0je ("TEST playback check — synonyms (do not publish)", 13:59 UTC) ALSO fails identically at 14:09–14:10 UTC — NOT a one-off upload failure. Files decode cleanly (zero ffmpeg errors; H.264 High L3.1, 720×1280 30 fps, yuv420p, +faststart) and play on TikTok + YouTube. Leading hypothesis: our audio (AAC mono 24 kHz) is outside Dailymotion's documented guidance (128 kbps AAC stereo, 44.1 kHz — secondary source). TEST 2 running: same video, audio re-encoded to AAC-LC 48 kHz stereo 128 kbps, video stream byte-copied (prototype-8/synonyms-round-1-test-audio48k.mp4, SHA ef03c0d9…), uploaded as private "TEST 2 playback check — audio 48kHz stereo (do not publish)". TEST 2 DONE 14:29 UTC — private xc0s4h2, "Details saved" 14:16 UTC; playback 14:26–14:28 UTC STILL FAILS identically (Studio 1k8h87p12fa9d7638bd; public 1k8h8rr3h0968fbd641, 1k8h8sucjda279a49d9) — AUDIO HYPOTHESIS DEAD. TEST 3 DONE 14:46 UTC — trivial 10 s landscape test-pattern clip (prototype-8/test-pattern-10s.mp4, SHA 02ccad80…), private xc0s8qi, AI label OFF, "Details saved" 14:34 UTC; playback 14:45–14:46 UTC STILL FAILS identically (Studio 1k8h99kls167ca4a39c; public 1k8h9tbj5a7e9d02b6b, 1k8h9u5uhed30bc504a) — FACTORY FILES FULLY EXONERATED; the failure affects ANY new video on this channel (account/channel-level or Dailymotion-side). Caveat: TEST 3 checked ~12 min after save; 19:45 run re-checks all three test videos at ~5 h. If still failing, next step is Dailymotion support with these Report IDs. Do NOT upload the back catalogue to Dailymotion until a test video plays. R1–R5 reads for EXP-020 are SUSPENDED until a Dailymotion video actually goes public.
| R2 | Nov 29 00:00 | | | | | | | | |
| R3 | Nov 29 17:00 | | | | | | | | |
| R4 | Dec 1 17:00 | | | | | | | | |
| R5 | Dec 5 17:00 | | | | | | | | |

**Interpretation limits (record with every read):** Dailymotion publishes no "Shown in feed" impression count, so a video with 0 views cannot be separated into "never sampled" vs "sampled and skipped". Use views + traffic-source split + retention as the closest signals. The platform judgement still rests primarily on YouTube's "Shown in feed" and TikTok's For You share; Dailymotion is a third, weaker data point. Minimum 3 paired videos before any platform judgement (same rule as YouTube).

---

## Open questions (verify at creation / first upload)

| # | Question | Status |
|---|---|---|
| 1 | Partner Program: real revenue share + view threshold as shown in Studio / Partner HQ | RESOLVED 2026-11-28 — NVP terms accepted (5% video / 10% embedded-on-own-sites / 5% website, $100 floor); account is Partner; videos show a "Monetized" tag automatically. |
| 2 | Maximum scheduling window (days ahead) | STILL UNPROVEN — no max shown at first upload; the 2026-11-29 09:00 schedule (EXP-019) tests ~31 h ahead. |
| 3 | Channel banner / cover image dimensions | RESOLVED — no banner field exists on Dailymotion (verified at creation). |
| 4 | Category list; is category mandatory on upload? | RESOLVED 2026-11-28 — no category field exists in the upload flow or the details page. |
| 5 | AI-toggle location in the upload form (advanced settings) | CONFIRMED 2026-11-28 — in the upload form's advanced settings; ON for EXP-020, verified on the details page after save. |
| 6 | What first/last name Google supplies at sign-up | RESOLVED — no first/last name fields at sign-up (Google account name shown as "test"). |
| 7 | Does Studio offer custom thumbnails? | RESOLVED 2026-11-28 — custom upload NOT offered; only "Select from video" (auto frames); frame selection failed to load twice at first upload; the default auto thumbnail was the frame-0 title card. |
| 8 | "Opt-out from AI training" toggle visible for a US account? | RESOLVED — the toggle IS visible for the US account (Uploads tab) but saving it fails with a site error (6 attempts across 2 tasks); the per-video AI label is set at upload instead. |
