# YouTube SEO & Shorts — Research Report

**Date:** 2026-11-28
**Purpose:** Learn YouTube SEO first, then create a professional YouTube channel ("The Quiz Teaser") and start posting Shorts — the SAME videos as on TikTok — to test whether the zero-reach problem is the videos or TikTok.
**Method:** Primary sources first. YouTube Help / YouTube Creator pages were read live on 2026-11-28 (crawled copies, minutes old). Secondaries were used only where the Help page itself was silent or where convergent independent sources cite an official page. Nothing in this report is taken from memory or from a single guide.
**Scope:** Research only. No account, channel, or video was created. Zero spend.

## Evidence key

- **[OFFICIAL]** — read live from a YouTube Help / YouTube Creator / YouTube Blog page in this session.
- **[OFFICIAL-2ND]** — an official page or document (Help page, Data API doc, official blog) quoted by convergent independent secondaries, or an official page not opened directly by me. Treat as strong but re-verify at creation time.
- **[PRACTITIONER-DATA]** — a measurement by creators, tools, or studies, with data shown.
- **[PRACTITIONER-CLAIM]** — widely repeated creator advice with no data behind it.
- **[UNPROVEN]** — no source found; do not use as a rule.
- **[INFERENCE]** — my reasoning from an official rule. Labelled as such; it is not a YouTube statement.

**Standing rule carried from the TikTok work:** never state a weight, threshold, or timeline YouTube does not publish. Where YouTube is silent, this report says so instead of filling the gap with a practitioner's number.

---

## §1 — How Shorts discovery works

### 1.1 The feed's job

[OFFICIAL — YouTube Help, "Search & discovery tips: Shorts", support.google.com/youtube/answer/11914225, read 2026-11-28]

- YouTube's system **"has no opinion about what type of Shorts you make"** and **"doesn't favor any particular format"**. There is no official "quiz format" penalty or bonus.
- Shorts are ranked on **performance + viewer personalization**. Personalization cues YouTube names: Shorts and channels the viewer has enjoyed before; topics and themes they have watched; trending songs and sampled audio they have engaged with.
- **Performance signals, in the order YouTube lists them:**
  1. **% of viewers who chose to view** — viewers who viewed the Short versus those who ignored it or tapped "not interested".
  2. **Average view duration** and **average % viewed**.
  3. **Likes** and **post-watch survey results**.
- **External factors YouTube names:** topic interest, competition ("Even Shorts with good performance metrics might not perform as well if other channels have Shorts that perform better"), and seasonality.
- **"There is no minimum posting cadence required for your videos to perform well."**
- **"Shorts performance doesn't negatively impact long form Video recommendations."**

### 1.2 Where Shorts surface

[OFFICIAL — same page]

- **Shorts tab:** ranked by performance + relevancy for each viewer.
- **Home:** the Shorts with the best chances of being enjoyed by that viewer.
- **Subscriptions:** the most recent Shorts from subscribed channels.
- **Search:** metadata match + click/watch behaviour.
- **Sounds & hashtags pages**, and the **Trends page**.

### 1.3 What "entering the Shorts feed" means — and how to tell

This is the single most important section for the factory, because it is where YouTube differs from TikTok in a way that makes the experiment possible.

[OFFICIAL — YouTube Help, "Content tab analytics tips: Shorts", support.google.com/youtube/answer/12942217, read 2026-11-28]

YouTube Studio Analytics → Content tab → **"Shorts" chip** reports two metrics that TikTok's web Studio does **not** give:

- **"Shown in feed"** — "the number of times that your Shorts showed in the Shorts Feed".
- **"How many chose to view"** — "the percentage of times that viewers viewed your Shorts versus swiped away".

**[INFERENCE — the diagnostic that makes the comparison work:]** On TikTok, the factory could never tell whether a video received zero For You *impressions* — web Studio gates per-video impressions behind 100 views, and the account-level "For You 0%" is a share of *views*, not impressions. On YouTube, "Shown in feed" **is** the impression count. The two numbers together give a clean two-stage diagnosis:

| Shown in feed | Views / chose-to-view | Meaning |
|---|---|---|
| **0** | — | The feed never sampled the Short. No conclusion about the video is possible. The test is **inconclusive**, not a failure. |
| **> 0** | Views ≈ 0, chose-to-view ≈ 0% | The feed sampled it and viewers swiped away. **This is evidence about the content/hook.** |
| **> 0** | Views > 0, engaged views > 0 | The Short won distribution. The content can perform. |

That is the measurement TikTok never gave the factory. It is the reason the YouTube experiment can answer a question the TikTok data cannot.

### 1.4 The seed-audience model (practitioner, not official)

[PRACTITIONER-CLAIM — Todd Sherman (YouTube product lead for Shorts), Creator Insider, Oct 2023; Jenny Hoyos, Dec 2024; consistent across creator guides]

YouTube finds a first set of people who may enjoy a Short and shows it to them; reach expands or tapers based on their response. No batch size, no threshold, and no timeline is published. Do not quote one. The model is useful as a mental picture only; the measurable version of it is "Shown in feed" (§1.3).

### 1.5 Originality and the Shorts feed — the Oct 1, 2026 update

[OFFICIAL-2ND — TeamYouTube Help Community post, "Prioritizing original content on Shorts", 1 Oct 2026, support.google.com/youtube/thread/470890423; reported by 9to5Google, ppc.land, air.io — the post itself was not opened directly by me]

> "we're updating our recommendation systems to further prioritize original content and reduce the reach of content re-uploaded from other creators without adding anything of your own."
> "Channels identified as primarily aggregating or re-uploading other creators' videos without significant changes will likely see less distribution within the Shorts feed."

**Factory reading [INFERENCE]:** this targets **other creators' content** — aggregation and re-uploads. Posting **our own original video** (our scripts, our voice, our renders) on a second platform is not what it describes. Cross-posting your own content is not penalized by this update. But see §7: the *monetization* policy on repetitive/template content is a separate, real risk for later.

---

## §2 — How Shorts views are counted (the Aug 2026 change)

[OFFICIAL — YouTube Help, "How engagement metrics are counted", support.google.com/youtubecreatorstudio/answer/2991785, read 2026-11-28]

- **"Beginning on 24 August 2026, views are counted the moment that a video starts to play across all formats, including Shorts, long-form videos (VOD) and live streams."**
- **YPP earnings and eligibility still use "engaged views"** (and engaged watch hours / qualified views), not the new start-of-play count.
- The old view metric survives as **"Engaged views"** in YouTube Analytics → **Advanced Mode** (viewers who chose to continue watching). Historical context [PRACTITIONER-DATA, consistent across secondaries]: on 31 Mar 2025 Shorts began counting every start/replay with no minimum watch time, and the old metric was renamed "Engaged views".
- **The exact "engaged view" definition is not published as a number of seconds.** YouTube describes it loosely as viewers who chose to continue watching. Record the imprecision: **"Engaged views" is the honest comparator for the TikTok experiment (a viewer who stayed), but its threshold is unpublished — never quote one.**
- Also on the page: **"Beginning November 2026, YouTube public view counts on video watch pages incorporate co-views"** (TV co-viewing estimates). Metrics **"may freeze or slow down while we verify they're legitimate"** and **"may take time to appear during the first few hours after your video is published."** Low-quality playbacks (multiple devices/windows) are discarded.
- **[INFERENCE for the experiment:]** the public "Views" number on a Short is the *start-of-play* count — a viewer who swipes after 0.5 s still counts. The number that means "someone stayed" is **Engaged views** (Advanced Mode). Compare the two, never the public number alone.

---

## §3 — Channel creation and "full settings"

### 3.1 What you need

[OFFICIAL — YouTube Help, "Create a YouTube channel", support.google.com/youtube/answer/1646861, read 2026-11-28]

- A **Google Account** is enough to watch, like, and subscribe. Uploading needs a channel.
- **Personal channel:** only you manage it; created under your Google Account.
- **Brand Account channel:** a channel with a different name than the Google Account, which can have multiple managers and owners. Creating a channel this way creates a new Brand Account.

**Factory recommendation [INFERENCE]:** create via a **Brand Account** under the factory Gmail. It separates the channel identity ("The Quiz Teaser") from the Google Account identity, and it allows more than one manager later. This is a recommendation, not a YouTube requirement. The factory Gmail is the intended account per the owner's order; no account work has been done in this research.

### 3.2 Creation steps (official)

[OFFICIAL — same page]

1. Sign in to YouTube on a computer or the mobile site.
2. Click your profile picture → **Settings** → **Account** → **"Add or manage your channel(s)"** → **"Create a channel"**.
3. Choose a profile picture and a channel name, choose a **Handle**, then **Create channel**.
4. For a Brand Account: from the channel list, **"Create a new channel"** → this creates a new Brand Account.

### 3.3 Handle

[OFFICIAL-2ND — YouTube Help handles page, quoted convergently by multiple guides (gpc.fm, vidIQ, creatoressentials, trackmedia, air.io); the Help page itself was not opened directly by me — verify at creation]

- Globally unique **@identifier**, **3–30 characters**; letters, numbers, `_`, `-`, `.`; cannot start or end with a separator; cannot resemble a URL or phone number; must follow Community Guidelines; not case-sensitive; cannot be sold or transferred.
- **Change limit: twice within any 14-day period** (both name and handle). The old handle URL redirects for **14 days**, then is released.
- Changing the channel **NAME** removes the verification badge; changing the handle does not. (Irrelevant at 0 subscribers, but record it.)
- The channel **name** is not unique — only the handle is.

**Factory choice:** handle **@TheQuizTeaser**, name **The Quiz Teaser** — same as TikTok. Check availability at creation; if taken, record the alternatives and decide then (do not guess a fallback now).

### 3.4 Profile (Customization → Profile)

[OFFICIAL — YouTube Help, "Manage your channel's profile", support.google.com/youtube/answer/2657964, read 2026-11-28]

- Name, handle, **description** (shown in the channel header and the About tab), pronouns (optional), translations for name/description (ADD LANGUAGE), channel URL (uses the unique channel ID), **up to 14 profile links** on the Home tab (the first link is prominent near the Subscribe button), and a contact email for business enquiries.
- **Channel description limit: 1,000 characters** [OFFICIAL-2ND — YouTube Data API documentation, quoted convergently by outlierkit, revid.ai, Clipchamp, socialk.it, postiz, wordcounter.ai, boldlytype, and others; the Help page on managing the profile does not state the number in its text]. The first **~100–150 characters** are what appears in the search snippet beside the channel [PRACTITIONER-DATA — measured from live channel pages by outlierkit, 12 Nov 2026]. Put the promise in the first sentence.

### 3.5 Branding (Customization → Branding)

[OFFICIAL — YouTube Help, "Manage your channel branding", support.google.com/youtubecreatorstudio/answer/10456525, read 2026-11-28]

| Asset | Official spec |
|---|---|
| **Profile picture** | JPG / GIF / BMP / PNG (no animated GIFs), **≤ 15 MB**, renders at **98×98 px** |
| **Banner** | Minimum upload **2048×1152 px, 16:9**; safe area for text/logos **1235×338 px** at that minimum dimension; recommended **2560×1440 px** (especially for TV); **≤ 6 MB**; no shadows, borders, or frames; the same image is cropped differently per device (TV shows all, desktop/mobile show a middle strip) |
| **Video watermark** | Settable here (Studio → Customization → Branding) |

**[INFERENCE — practitioner diagrams cite 1546×423 as the safe area at 2560×1440 scale; that is the same ratio as the official 1235×338 at 2048×1152.** Design the banner at 2560×1440 and keep all text/logos inside the central 1546×423 strip.]

The factory already has a profile picture (white question mark + glowing yellow lightbulb on vivid violet, 1600×1600 PNG, `factory/brand/tiktok-profile-picture.png`) — reusable as-is. **The banner does not exist yet**; it must be produced (same violet + lightbulb identity, "THE QUIZ TEASER" + tagline, centred in the safe area) before the channel is presented as finished.

### 3.6 Country, language, channel keywords

- **Settings → Channel → Basic info** holds **country of residence** and **channel keywords** (500 characters total) [PRACTITIONER-DATA — multiple 2026 guides confirm the field still exists in Studio; the Help pages I opened do not enumerate it].
- **Channel keywords are NOT deprecated as a field.** What was retired is different: in the **13 Nov 2026 Studio update** (desktop Studio renamed Analytics → **Insights**, Trends tab → **Research tab**, "Ask Studio" arrived on the Studio mobile app), **saved keywords were removed from desktop Studio** (still in the mobile app; CSV download via a Research notification for 3 months) [PRACTITIONER-DATA — iamcreator.io, ppc.land, maccus.fr]. Do not confuse the two: **saved keywords (Research tab) retired on desktop; channel keywords (Settings → Channel → Basic info) still exist.** Channel keywords are a weak marginal signal for channel categorisation, not a ranking lever [PRACTITIONER-DATA].
- **Country setting — an open decision, not a lever.** YouTube does not publish that the channel's country drives Shorts distribution. **Do not fake a location.** Set it truthfully to the account's country and record the choice. The factory must not infer the owner's country of residence from his device timezone or from the TikTok account's UK region; the Google account's existing country stands unless the owner directs otherwise. (This mirrors the factory's standing never-fake-location rule.)
- **Language:** set the channel/video language to **English (United States)** — the audience is the US. This is a metadata setting, not a location claim.

### 3.7 Verification — three different things

[OFFICIAL — YouTube Help, "See and unlock features with phone verification", support.google.com/youtube/answer/9722880, read 2026-11-28]

| Tier | How to get it | What it unlocks |
|---|---|---|
| **Standard** | Create a channel | Upload videos, create playlists, add collaborators (subject to daily limits) |
| **Intermediate** | **Phone verification** — Studio → Settings → Channel → Feature eligibility → "Features that require phone verification" → Verify phone number (SMS or voice code) | **Custom thumbnails**, live streaming, videos longer than 15 minutes, appeal copyright claims |
| **Advanced** | Phone verification **+** sufficient channel history, **or** an ID / video verification offered by YouTube | Pin comments, clickable links in long-form descriptions/posts, **Content ID appeals, related-video on Shorts, A/B thumbnail testing**, YPP application, higher daily limits |

**Verification badge (grey checkmark) is a fourth, separate thing** — it requires **100,000 subscribers** [PRACTITIONER-DATA — vidIQ, contentstudio, creatoressentials, consistent] and unlocks **no extra features**. Do not confuse it with phone verification.

### 3.8 ⚠️ BLOCKER — phone verification

**Phone verification needs a phone number and a 6-digit code delivered by SMS or voice call.** The factory has no phone number in its custody, and the owner's phone is a closed path under his standing rules (no phone actions from him — recorded 2026-11-24). Consequences:

- **The channel CAN be created and Shorts CAN be uploaded without phone verification** (Standard features).
- **Custom thumbnails for Shorts CANNOT be used** until the account is phone-verified (Intermediate). This is the only first-week feature the blocker actually removes.
- **Related-video links and pinned comments** need Advanced access (channel history or ID verification) — also unavailable at launch, regardless of the phone.
- This is a **known blocker to record and escalate to the owner at creation time**, not a problem to solve by borrowing a number or faking one. The channel launches without custom thumbnails; the first Short uses the auto-generated thumbnail (YouTube picks a frame), and custom thumbnails are added the moment verification is possible.

### 3.9 Upload defaults

[OFFICIAL-2ND — YouTube Help, "Set default upload settings", quoted by creatorplaybook and minitool; the Help page itself was not opened directly — verify in Studio]

Studio → Settings → **Upload defaults**: Basic info (default title — leave blank, unique per video; default description — boilerplate tail only, never a full copied description; tags; **visibility — Unlisted is the safe default**) and Advanced settings (licence, category, video language, caption certification, comments, subscriber-feed notification).

**Defaults apply ONLY to videos uploaded through the browser at youtube.com/upload** — mobile and editor uploads ignore them. **Audience (Made for Kids or not) is set separately per channel/video (COPPA)** — see §5.7.

**Factory defaults to set at creation [INFERENCE]:** visibility **Unlisted** (upload, finish metadata, check, then publish — the safety net); video language **English (United States)**; category **Entertainment** (quiz/trivia; a weak signal, but the closest fit); licence **Standard YouTube Licence**; comments **on**; subscriber-feed notification **on**. Default description = the fixed tail only (hashtag block + channel line), never the video-specific text.

### 3.10 What "full settings" means in practice

A channel is "fully set up" when: name + handle + description + profile picture + banner + links + country/language + channel keywords + upload defaults are all filled, **and** the verification tier is recorded (Standard at launch; Intermediate/Advanced blocked — see §3.8). The checklist in `research/youtube-channel-checklist-2026-11-28.md` turns this into step-by-step actions with exact values.

---

## §4 — Shorts specs (does the factory's output fit?)

[OFFICIAL — YouTube Help, "Upload YouTube Shorts", support.google.com/youtube/answer/12779649, and "Shorts: Upload videos up to 3 minutes long", support.google.com/youtube/answer/15424877, both read 2026-11-28]

| Spec | Official rule |
|---|---|
| **Max length** | **3 minutes (180 s)** — since **15 Oct 2024**, any square or vertical video up to 3 minutes uploaded on/after that date is categorised as a Short (standard channels; Official Artist Channels from 8 Dec 2025). Earlier uploads stay long-form. |
| **Aspect ratio** | Square or vertical (9:16 is the Shorts format) |
| **Max upload resolution** | **1080p** (1080×1920 at 9:16 — arithmetic, not a published "recommended" pixel size; YouTube publishes no recommended pixel size for Shorts) |
| **File** | MP4 / H.264 + AAC-LC is the practical export; general upload limits are 256 GB / 12 h for verified accounts [PRACTITIONER-DATA] |
| **Batch** | Up to **15 short videos at a time** via multi-select; click EDIT DRAFT to complete details before publishing |
| **Default privacy** | Ages 13–17 = private; **18+ = public** |
| **Music** | Most YouTube Audio Library songs up to **90 s** in a 3-minute Short (some limited to 60/30 s); royalty-free Audio Library music gets no Content ID claim |
| **Copyright claims** | **"Any Short over 1 minute with an active copyright claim of any type (including a manual claim) is blocked globally"** — not playable, not recommended, not monetization-eligible; no channel penalty; unblocks when the claim is resolved |

**Factory fit [INFERENCE]:** our videos are **720×1280, 90–147 s, H.264+AAC, Kokoro voiceover, no third-party music** — every one of them already meets the Shorts spec as-is. **No re-encode is needed.** 720p is accepted (1080p is the max, not a requirement). For future renders, 1080×1920 would be the better master — a recommendation, not a blocker.

**One conflict to record, honestly:** a secondary guide (captson, Oct 2026) claims that from 24 Sep 2026 Shorts over 1 minute with a copyright claim "will no longer be automatically blocked and may remain playable". The live Help page I read on 2026-11-28 still says **blocked globally**. The Help page is the primary source and wins until it changes. **It does not affect the factory** — our videos carry no third-party music or footage, so no claim can arise from them.

**Minimum length:** no official minimum length is published. The "15 seconds" figure in many guides is a holdover from the old Shorts camera default, never a publishing requirement [PRACTITIONER-CLAIM].

---

## §5 — Video SEO for Shorts

### 5.1 Title

[OFFICIAL — YouTube Help, "Edit video settings", support.google.com/youtube/answer/57404, read 2026-11-28]

- **Title limit: 100 characters** (no `<` or `>`).
- **Put the topic phrase first** [PRACTITIONER-CLAIM — consistent across creator guides; YouTube's own search page says relevance is judged on title, tags, description, and video content]. Keep it under ~60 characters so it displays cleanly on mobile [PRACTITIONER-CLAIM].
- **Naming difference to record (factory rule):** on TikTok the on-screen text is the "title" and the upload field is the "description". On YouTube the **title field IS the title** — use the same wording as the on-screen title card (e.g. "Can You Find the Synonym? | Quiz Challenge"). The description field works the same way on both platforms.

### 5.2 Description

[OFFICIAL — same page: **description limit 5,000 characters** (5,000 bytes via the API — emoji and non-Latin characters consume it faster).]

- Only the **first 1–2 lines** are visible without tapping "…more" — put the searchable phrase and the hook there [PRACTITIONER-CLAIM, universally agreed].
- **Factory form [INFERENCE — mirrors the TikTok form for cross-platform comparability]:** line 1 = the topic phrase in a natural sentence; line 2 = the score prompt; end with 3–5 topic hashtags. Keep it **150–300 characters**, the same range as the TikTok descriptions (measured 166–225 chars on EXP-005..018). One unique description per video; never copy a full description across videos.
- Descriptions are a search input: YouTube's search help names **title, tags, description, and video content** as relevance signals [OFFICIAL-2ND — YouTube Help "How YouTube search works", quoted by polytested/Clyper; the page itself was not opened directly]. Engagement (watch time for that search) and quality (expertise/trustworthiness) are the other two ranking inputs. YouTube does not accept payment for organic placement.

### 5.3 Hashtags

[OFFICIAL — YouTube Help, "Find playlists & videos using hashtags", support.google.com/youtube/answer/6390658, read 2026-11-28]

- Hashtags go in the title or description and link to a results page of videos sharing the hashtag.
- **Up to 3 description hashtags "considered most engaging" appear by the video title.**
- **Over-tagging: "If a video or playlist has more than 60 hashtags, we'll ignore each hashtag on that content."** The "15 hashtags" figure in many guides is an **old rule replaced in 2021** — verified via Wayback copies by a secondary (DigitalTreed, 26 Oct 2026). Do not use 15.
- Over-tagging **"may result in the removal of your video from your uploads or from search"**. Hashtags must follow Community Guidelines and be directly related to the video.
- **Practical default [INFERENCE]: 3–5 relevant topic hashtags** (e.g. #Quiz #Trivia #Riddles #BrainTeaser #QuizTime) — the same set as TikTok, for comparability. Never #fyp/#foryou/#viral; never a tag for a topic the video does not cover.

### 5.4 The #Shorts tag — not needed

[PRACTITIONER-DATA — consistent across revid.ai, clyper.io, hollyland, vidrial]

**#Shorts is NOT required.** YouTube classifies by aspect ratio + duration automatically (see §4). Including it is harmless but wastes one of the visible hashtag slots. Use the 3–5 topic hashtags instead.

### 5.5 Tags (the tag field)

[OFFICIAL — YouTube Help, "Add tags to your YouTube videos", support.google.com/youtube/answer/146402, read 2026-11-28]

> "Your video's title, thumbnail, and description are more important pieces of metadata for your video's discovery… Tags can be useful if the content of your video is commonly misspelled. **Otherwise, tags play a minimal role in your video's discovery.**"

- Tag field: **500 characters total** (commas count). Do **not** paste tags into the description — that violates the spam policy.
- **Factory practice [INFERENCE]:** fill the tag field with the same 3–5 topic words (quiz, trivia, riddles, brain teaser, general knowledge) for completeness, but never treat tags as a ranking lever. They are not one.

### 5.6 Thumbnails for Shorts

[OFFICIAL — YouTube Help, "Add custom thumbnails", support.google.com/youtube/answer/72431, read 2026-11-28]

- **Custom thumbnails for Shorts exist** and are set in **YouTube Studio on a computer**; **the account must be verified** (phone verification — see §3.8).
- Steps: Studio → Content → Shorts tab → click the Short → below "Thumbnail" click **Upload file**. Recommended aspect **9:16**; recommended **2160×3840**, minimum height 640 px; JPG/PNG; desktop max **50 MB**.
- **Expansion (Nov 2026):** custom Shorts thumbnails rolled out to YPP creators in July 2026 and were opened to **all creators on desktop and mobile from 23 Nov 2026**, announced by CEO Neal Mohan on Threads/X [PRACTITIONER-DATA — multiple secondaries, Nov 2026]. **Tension to record:** the Help page I read still says "YouTube Studio on a computer" and "account must be verified"; the mobile part of Mohan's announcement is not yet reflected in the Help page. Treat mobile custom thumbnails as unconfirmed-by-Help-page; treat phone verification as still required.
- **How much thumbnails matter for Shorts:** barely inside the feed (autoplay — the viewer never sees a thumbnail), but they matter on the channel page, shelves, and search [PRACTITIONER-CLAIM, widely agreed]. A/B thumbnail testing remains **long-form only** [PRACTITIONER-DATA].
- **Factory consequence:** at launch (no phone verification) the first Shorts use YouTube's auto-selected frame. The factory's videos already open with a clean title card at frame 0, so the auto thumbnail should be the title card — verify at upload. Custom thumbnails are a later upgrade, not a launch blocker.

### 5.7 Audience setting (Made for Kids) — a legal setting, not SEO

Set per video in the upload flow (COPPA). Our content is general-audience quiz content for adults; set **"No, it's not made for kids"** on every upload. Setting a general-audience video as "Made for Kids" would disable comments and other features; setting a kids-directed video as not-made-for-kids would be a COPPA violation. Record the choice on every upload. [INFERENCE from the COPPA rule; the upload flow enforces the question.]

### 5.8 Captions / subtitles

YouTube auto-generates captions for uploaded videos, and creators may upload their own subtitle files (SRT) in Studio. Our videos already carry **burned-in, word-timed captions** — the viewer sees them regardless of YouTube's caption track. Uploading an SRT is optional extra metadata, not a requirement. **[UNVERIFIED in this study — the subtitles Help page was not opened; verify in Studio at first upload whether an SRT adds any discoverability for Shorts.]** Do not claim a caption benefit until verified.

### 5.9 Playlists

Shorts can be saved to playlists, and "Playlists" is a reported traffic source in Shorts Analytics (§9). Create one playlist per series ("Quiz Shorts", "Riddles", "Two Truths and a Lie", "Synonyms") and add each Short to its series playlist at upload. [OFFICIAL-2ND — YouTube playlists help via hookspring summary; the playlists Help page was not opened directly.]

### 5.10 Pinned comments

Available on Shorts. Pinning a comment needs **Advanced feature access** [OFFICIAL-2ND — creatoressentials; the pin-comments Help page was not opened directly]. Unavailable at launch (see §3.8). When unlocked, pin the score prompt ("Drop your score in the comments!") on each Short. Do not promise it before then.

### 5.11 Related video on a Short — the only clickable link

[OFFICIAL — YouTube Help, "Add a related video to your Short", support.google.com/youtube/answer/14075157, read 2026-11-28]

- Add **after** upload: Studio → Content → click the Short → **Related Video** → select one of your own videos / Shorts / live streams → SAVE.
- Viewers see a **clickable link below the channel handle**. The target must be public or unlisted and follow Community Guidelines.
- **Requires Advanced feature access.** Unavailable at launch.
- **This is the ONLY clickable link YouTube documents for a Short.** URLs in Shorts descriptions or comments are **non-clickable** (a spam measure since Aug 2023) [OFFICIAL-2ND — YouTube's clickable-links page, cited by everpop/hookspring].

### 5.12 End screens and cards — do NOT apply to Shorts

[PRACTITIONER-DATA — unanimous across gbtimes, youseo, chapter-generator, aknmimm, tublify, digitash, pixotter, chefleez, hookspring]

**End screens and cards are a long-form feature and do not render in the Shorts feed**, even if Studio lets you add them. End screens need a video ≥ 25 s with elements in the final 5–20 s — a long-form mechanic. Substitutes for a Short: the related-video link (§5.11, when unlocked), a pinned comment (§5.10, when unlocked), the channel page, and an on-screen/verbal CTA inside the video itself. Do not spend time adding end screens to Shorts.

---

## §6 — AI disclosure (the YouTube label)

[OFFICIAL — YouTube Help, "Disclosing use of altered or synthetic content", support.google.com/youtube/answer/14328491, read 2026-11-28; and TeamYouTube community update, 27 May 2026]

- Creators **must disclose** when AI **meaningfully alters or generates photorealistic content**: a real person appearing to say or do something they didn't; altered footage of a real event or place; a realistic scene that didn't occur; music as the main focus.
- Disclosure is via the **'AI use' setting** in the Attributes section during upload (Yes/No); a label is added to the video.
- **"Disclosing AI content won't limit a video's audience or impact its eligibility to earn money."** — the same official line as TikTok's AI label.
- **Not required:** minor aesthetic edits; production assistance such as AI-generated scripts/outlines; **non-realistic content such as animations or fantastical scenes**.
- YouTube may **auto-apply a label** (its own GenAI tools, C2PA metadata, internal detection); creators can usually correct an error via the survey — except content made with YouTube's AI tools, C2PA metadata, or content labelled after manual review. Consistent non-disclosure risks manual labelling, content removal, or YPP suspension.

**Factory decision [INFERENCE from the official rule — record it per video]:** our videos are **animated/text-based quiz content with an AI voiceover** — no real person, no realistic scene, no altered footage. The disclosure rule as written does **not** require a "Yes". Answer **"No"** on the 'AI use' survey at upload and record the choice. If YouTube auto-applies a label, accept it and record it — do not fight it, and do not claim it hurts distribution (YouTube says it does not).

**Contrast with TikTok, for the record:** on TikTok the factory turns the AI-generated label ON for every video (mandatory for realistic AI content; TikTok confirms it does not affect distribution). On YouTube the equivalent is the 'AI use' survey, and the honest answer for our non-realistic content is "No". The two platforms' rules differ; do not copy the TikTok choice onto YouTube.

---

## §7 — Originality: reused / inauthentic content (monetization, not distribution)

[OFFICIAL — YouTube Help, "YouTube channel monetization policies", support.google.com/youtube/answer/1311392, and TeamYouTube FAQ, read 2026-11-28]

- Monetization review requires content to be **your original creation** and **"not be mass-produced, generic, repetitive, or manipulative"**.
- **"Generic or repetitive content includes content that looks like it's made with a template, or that may feel repetitive to viewers after watching several videos in a row from the same channel."**
- Not allowed to monetize: **"similar or repetitive content with low educational value, commentary, narratives, or minimal variation across videos"** — the substance of each video must be "materially varied".
- **"Reused content"** = repurposing content already on YouTube or another online source without significant original commentary, substantive modifications, or educational/entertainment value (examples: compilations with little narrative, short videos compiled from other social media, content uploaded many times by other creators).
- **15 July 2025 update:** "repetitious content" was renamed **"inauthentic content"** (repetitive or mass-produced); no change to the reused-content policy.
- TeamYouTube FAQ: "Channels using AI can still be eligible for monetization, provided they follow YouTube's monetization policies… if the content is not clearly original or if we cannot tell that you made the content" it can be rejected.

**Factory reading — three distinctions that matter:**

1. **Posting OUR OWN original video on two platforms is not "reused content" under this policy.** The policy targets other creators' work and content already on YouTube. Our videos are original creations; cross-posting them is not what "reused" describes.
2. **BUT the near-identical template risk is real for YPP review later.** The factory's quiz rounds are near-identical in structure, visuals, and voice — they sit near the "generic or repetitive / looks like it's made with a template" line, exactly as they sit near TikTok's originality line ("reproduced with only slight modifications, including… fixed texts", at TikTok's sole discretion). This is a **monetization-eligibility** risk, not a distribution risk, and it is months away (YPP needs 1,000 subs first). Record it; do not redesign the format for it now.
3. **The Oct 1, 2026 Shorts-feed update (§1.5) is a RECOMMENDATION change; this policy governs MONETIZATION.** Do not conflate them. A video can be distributed fine and still fail YPP review later, or vice versa.

---

## §8 — Posting practice: frequency

[OFFICIAL — §1.1] **"There is no minimum posting cadence required for your videos to perform well."** That is the whole of what YouTube publishes about frequency.

Everything else — "post 1–3 Shorts a day", "best time to post", "post daily for 30 days" — is **PRACTITIONER-CLAIM**. No official basis exists for any of it.

**Factory choice [INFERENCE — experimental design, not a YouTube rule]:** mirror the TikTok cadence for the paired videos (same video, same day, as close in time as possible) so the comparison is clean. The cadence is chosen for the experiment, not because YouTube rewards it.

---

## §9 — Analytics: the exact metrics to read for a Short

[OFFICIAL — YouTube Help, "Content tab analytics tips: Shorts", support.google.com/youtube/answer/12942217, read 2026-11-28]

**Where:** YouTube Studio → Analytics → **Content tab** → **"Shorts" chip**. (Note: the 13 Nov 2026 Studio update renamed Analytics → **Insights** on desktop; Help pages lag the rename — the metrics are the same, the tab name may differ. **Advanced Mode** still holds the raw reports.)

**Per-Short metrics that matter for the experiment, in reading order:**

| Metric | What it is | Why it matters |
|---|---|---|
| **Shown in feed** | Times the Short showed in the Shorts Feed | **The gate.** 0 = never sampled = inconclusive (§1.3). This is the number TikTok never gave us. |
| **How many chose to view** | % of times viewers viewed vs swiped away | The hook test. The Shorts equivalent of a click-through rate — there is no thumbnail CTR in the feed. |
| **Views** | Public count, start-of-play since 24 Aug 2026 (§2) | Headline number only. Never compare it alone. |
| **Engaged views** | Old view definition (viewers who chose to continue watching), in **Advanced Mode** | The honest "someone stayed" count. The comparator for TikTok views. |
| **Average view duration** | Mean seconds watched | Retention signal #1. |
| **Average % viewed** | Mean % of the video watched | Retention signal #2. YouTube names both, in that order (§1.1). |
| **Likes** (change in likes minus dislikes) | Net likes | Engagement signal #3. |
| **Comments, Shares** | Counts | Engagement; shares are the strongest spread signal. |
| **Subscribers** (change vs typical) | Subs gained/lost from the Short | The return-loop signal. |
| **Traffic sources** | Overall, External sites and apps, YouTube search terms, Suggested videos, **Playlists** | Where the views came from. "Shorts feed" vs "Browse" vs "Search" is the split that answers the experiment. |

**Also available:** Top Shorts by views; Top remixed. YouTube's advice: compare same-format videos (audience behaviour differs by format); look at both performing and non-performing content.

**Realtime vs daily [PRACTITIONER-DATA — sprizzy; YouTube's overview page was not opened]:** Realtime shows 60-minute / 48-hour estimates; daily reports lag a few days and are the stable numbers. **Rule for the experiment: read Realtime at R1/R2 for the gate check (Shown in feed > 0?), but judge only on the daily numbers at R5 (7 days).**

**What YouTube does NOT publish (for the record):** no ranking weights or formula; no test-batch size; no "normal" initial view count; no viewed-vs-swiped-away target (blogs quote 70–80% as a pass mark — **no YouTube source**; do not use it); no per-video impression counts beyond "Shown in feed"; no dollar RPM for Shorts.

---

## §10 — Monetization / YPP basics for Shorts (context only, not the goal)

### 10.1 Current thresholds

[OFFICIAL — YouTube Help, "YouTube Partner Program overview & eligibility", support.google.com/youtube/answer/72851, read 2026-11-28]

To join YPP you must: follow the channel monetization policies; live in a YPP-available country/region; have **no active Community Guidelines strikes**; have **2-Step Verification** on; have **advanced features access**; and link **one active AdSense for YouTube account**.

**Eligibility (either route):**
- **1,000 subscribers + 4,000 qualified watch hours in the last 12 months**, OR
- **1,000 subscribers + 10 million qualified Shorts views in the last 90 days.**

Shorts-feed watch hours do **not** count toward the 4,000 hours. Qualified Shorts views = **public** Shorts appearing in the Shorts Feed (private/unlisted/deleted/ad-campaign/image-post views don't count). Review typically takes **~1 month**; appeal within 21 days, re-apply after 30 days (90 days after a second rejection). Monetization can be switched off on channels inactive (no upload/post) for **6+ months**. Ads may run on non-YPP content with no revenue share to the creator.

**Revenue share [OFFICIAL-2ND]:** creators keep **45% of the Shorts Creator Pool** (announced Sept 2022; quoted by nealschaffer and others — the original announcement was not opened directly by me). Verify before citing as OFFICIAL.

**Fan funding / Shopping (earlier tier):** 500 subscribers + 3,000 qualified watch hours in the last year, or 3M qualified Shorts views in the last 90 days [OFFICIAL — confirmed on the 2027-changes page, §10.2].

### 10.2 The 2027 changes — verified live

[OFFICIAL — YouTube Help, "Changes to the YouTube Partner Program", support.google.com/youtube/answer/12843009, read 2026-11-28; announced on the official YouTube Blog, 10 Aug 2026]

**From 1 February 2027, for NEW applicants:**
- **1,000 subscribers + 8,000 qualified watch hours in the last 365 days**, OR **20 million qualified Shorts views in the last 90 days**. (Doubled from 4,000 hours / 10M views.)
- Existing partners keep their place but must **accept the updated terms by 31 January 2027**.

**From 1 February 2027, Shorts earnings:**
- A partner earns from the **Shorts Creator Pool only in months with 10M qualified Shorts views over the trailing 90 days**. Missing the threshold does **not** remove the channel from YPP and does **not** affect long-form earnings.
- **Targeted Shorts Ads:** if an advertiser targets a group of five or fewer channels, eligible creators earn a direct **45% revenue share** from those placements, on top of the general Creator Pool.

**From 1 February 2027, "active channel" definition (to stay in YPP):** any one of — 1,000 qualified watch hours in the past 365 days, OR 1 million qualified Shorts views in the last 90 days, OR **2 long-form videos or 5 Shorts uploaded every 90 days**. Channels that drop below get a **90-day window** to meet one of the requirements.

**Factory note [INFERENCE]:** YPP is months away (1,000 subscribers first) and the thresholds just doubled. The experiment's purpose is diagnosis, not monetization. Do not let YPP numbers shape any video decision. The only YPP-relevant fact for now is the template/repetitive-content risk in §7.

---

## §11 — The cross-platform experiment: same video, TikTok + YouTube Shorts

### 11.1 The question

**Is the zero reach caused by the videos, or by TikTok?** The owner ordered this test on 2026-11-28 00:15 UTC: post the same video on both platforms and compare.

### 11.2 What the comparison CAN prove

| Outcome (after 7 days, per video) | What it proves |
|---|---|
| **YouTube: Shown in feed > 0 AND engaged views > 0; TikTok: For You 0%** | **Strong evidence the problem is TikTok-side.** The same content won distribution elsewhere. It does NOT prove *which* TikTok mechanism (automation, trust, template, region) — only that the content can perform. |
| **YouTube: Shown in feed > 0, chose-to-view ≈ 0%, engaged views ≈ 0; TikTok: 0** | **Evidence about the content/hook.** The feed sampled it on YouTube and viewers swiped away. The hook or format is the problem, on both platforms. |
| **YouTube: Shown in feed = 0; TikTok: 0** | **Nothing.** The test is inconclusive. A new YouTube channel also starts cold; the Short may simply never have been sampled. Do not call this "the videos are bad". |
| **YouTube: views > 0; TikTok: views > 0** | The problem was TikTok-specific and is now moot for that video — or the new browser profile (profile3) fixed it. Record which. |
| **YouTube: strong; TikTok: strong** | Both platforms distribute the content. The factory's distribution problem is over; the work moves to format judgement (M7). |

### 11.3 What the comparison CANNOT prove

- **It cannot prove the videos are good.** One Short getting views proves distribution happened, not that the format is strong. Format judgement still needs the 7-day / 1,000-view rule and multiple videos.
- **It cannot prove the videos are bad.** Zero on both platforms is the expected result for a brand-new channel on a second platform that also starts cold. The asymmetry in §11.2 is the whole point: only the "sampled and rejected" row is evidence against the content.
- **It cannot identify the TikTok mechanism.** Even a clean YouTube win leaves automation vs trust vs template vs region unresolved on TikTok. It only moves the diagnosis from "maybe the content" to "the content can win distribution; the block is TikTok-side".
- **It cannot compare engagement rates across platforms at n≈0.** A Short with 12 views and a TikTok video with 0 views are both below any statistical threshold. Compare *distribution* (Shown in feed vs For You %), not rates.

### 11.4 Measurement protocol

**Paired videos:** the same master file, posted to both platforms. Minimum **3 paired videos** before any platform judgement (one video never decides a format — the factory's standing rule). Ideally the next 3 EXP videos.

**Posting:** post to YouTube the **same day** as TikTok, as close in time as possible; record the exact lag. Title and description carry the same topic phrase on both platforms (adapted only to each platform's field rules — §5.1). Do not change the video between platforms (same file, same SHA).

**Fixed read times (aligned with the TikTok R1–R5 rhythm from the M7 prep):**

| Read | When | Purpose |
|---|---|---|
| R1 | +1 h | Gate check: is "Shown in feed" > 0 yet? (Realtime — indicative only) |
| R2 | +7 h | Gate check (Realtime) |
| R3 | +24 h | First branch-capable read: sampled or not? |
| R4 | +72 h | Distribution trend |
| R5 | +7 days | **Judgement read — daily (stable) numbers only** |

**Metrics at every read (per video, per platform):**

- YouTube: Shown in feed · How many chose to view (%) · Views (public) · **Engaged views** (Advanced Mode) · Avg view duration · Avg % viewed · Likes · Comments · Shares · Subs gained · Traffic sources (Shorts feed / Browse / Search / Playlists / External).
- TikTok: views · For You % · profile % · likes · comments · shares · (impressions: unmeasurable from web — record as "unmeasured", never as 0).

**Confounds to record on every paired video:** publish time (UTC) on each platform and the lag; channel age in days (YouTube) and account age (TikTok); subscriber/follower counts at publish; which EXP number and which master SHA; whether phone verification is done (affects thumbnails only); upload route (browser — upload defaults apply — vs mobile); any Content ID claim; any "not suitable" / ineligibility notice; any strike or warning.

**Decision rule (after 3 paired videos):**
- If YouTube shows distribution (Shown in feed > 0 and engaged views > 0) on **≥ 2 of 3** while TikTok stays at 0% For You → the TikTok-side diagnosis strengthens **decisively**; the factory's next work is the TikTok mechanism (automation/trust/template), not the content.
- If YouTube shows **Shown in feed = 0 on all 3** → the test is **inconclusive** (both platforms cold). Do not redesign the format on this evidence. Consider waiting longer (new channels can take weeks to be sampled — **no official sampling timeline exists**; [PRACTITIONER-CLAIM] creators commonly report Shorts taking off weeks later) and re-reading at 30 days.
- If YouTube shows **Shown in feed > 0 with chose-to-view ≈ 0% on ≥ 2 of 3** → the hook/content is the problem; the factory's next work is the hook (M2/HOOKS), not the platform.

### 11.5 The one honest asymmetry to keep in mind

On YouTube, a zero is **diagnosable** (Shown in feed tells you whether the feed tried). On TikTok, a zero is **not** (impressions are gated behind 100 views). That is why this experiment can answer a question the TikTok data cannot — and why a YouTube zero must never be read as "the video failed" without checking "Shown in feed" first.

---

## §12 — Blockers and open questions

| # | Item | Status |
|---|---|---|
| B1 | **Phone verification** — needs the owner's phone (SMS/voice code). Blocks custom thumbnails (Intermediate) and, with channel history, Advanced features (related video, pinned comments). Channel creation and Shorts upload work without it. | **BLOCKER — owner decision at creation time.** Do not borrow or fake a number. |
| B2 | **Banner image** — does not exist yet (2560×1440, text inside central 1546×423). Profile picture exists and is reusable. | Production task before the channel is presented as finished. |
| B3 | **Channel country** — set truthfully; do not fake US. The Google account's existing country stands unless the owner directs otherwise. | Decision at creation; record the choice. |
| B4 | **Handle availability** — @TheQuizTeaser must be checked at creation. | Check then; do not guess a fallback now. |
| Q1 | Do uploaded subtitle files (SRT) add any discoverability for Shorts? | **UNVERIFIED in this study.** Verify in Studio at first upload. |
| Q2 | Is the mobile custom-thumbnail expansion (Neal Mohan, 23 Nov 2026) reflected in the Help page yet? | Help page still says desktop-only. Re-check the Help page before relying on mobile. |
| Q3 | Copyright-claim rule conflict: live Help page says Shorts > 1 min with a claim are "blocked globally"; a secondary claims a 24 Sep 2026 change to "playable". | Help page wins. **Irrelevant to the factory** (no third-party music/footage). Re-check only if a claim ever appears. |
| Q4 | Handle change rules (twice in 14 days, 14-day redirect) rest on secondaries quoting the Help page. | Verify on the handles Help page at creation. |
| Q5 | Exact "engaged view" threshold (seconds). | **Not published by YouTube.** Record the imprecision; never quote a number. |
| Q6 | The 45% Shorts Creator Pool share. | **OFFICIAL-2ND** (Sept 2022 announcement via secondaries). Verify from the original announcement before citing as OFFICIAL. |
| Q7 | A "viewed-vs-swiped-away" pass mark (blogs quote 70–80%). | **No YouTube source.** Do not use it. Judge by comparison across our own Shorts, not a magic number. |

---

## §13 — Sources

### Official pages read live, 2026-11-28

1. YouTube Help, "Search & discovery tips: Shorts" — support.google.com/youtube/answer/11914225
2. YouTube Help, "Content tab analytics tips: Shorts" — support.google.com/youtube/answer/12942217
3. YouTube Help, "How engagement metrics are counted" — support.google.com/youtubecreatorstudio/answer/2991785
4. YouTube Help, "Create a YouTube channel" — support.google.com/youtube/answer/1646861
5. YouTube Help, "Manage your channel's profile" — support.google.com/youtube/answer/2657964
6. YouTube Help, "Manage your channel branding" — support.google.com/youtubecreatorstudio/answer/10456525
7. YouTube Help, "See and unlock features with phone verification" — support.google.com/youtube/answer/9722880
8. YouTube Help, "Edit video settings" — support.google.com/youtube/answer/57404
9. YouTube Help, "Find playlists & videos using hashtags" — support.google.com/youtube/answer/6390658
10. YouTube Help, "Add tags to your YouTube videos" — support.google.com/youtube/answer/146402
11. YouTube Help, "Add custom thumbnails" — support.google.com/youtube/answer/72431
12. YouTube Help, "Upload YouTube Shorts" — support.google.com/youtube/answer/12779649
13. YouTube Help, "Shorts: Upload videos up to 3 minutes long" — support.google.com/youtube/answer/15424877
14. YouTube Help, "Disclosing use of altered or synthetic content" — support.google.com/youtube/answer/14328491
15. YouTube Help, "Add a related video to your Short" — support.google.com/youtube/answer/14075157
16. YouTube Help, "YouTube channel monetization policies" — support.google.com/youtube/answer/1311392
17. YouTube Help, "YouTube Partner Program overview & eligibility" — support.google.com/youtube/answer/72851
18. YouTube Help, "Changes to the YouTube Partner Program" — support.google.com/youtube/answer/12843009
19. TeamYouTube community update, 27 May 2026 (AI disclosure model) — via search result, official community post
20. YouTube Official Blog, 10 Aug 2026, "New opportunities to earn and changes to the YouTube Partner Program" — cited convergently; the blog post itself was not opened directly

### Secondaries used (convergent, cited where they carry a claim)

- vidIQ, nealschaffer, dev.to, hookstudio, outlierkit, fourcents — 2027 YPP changes (all citing the official blog + Help page 12843009; the Help page was then read live — see #18).
- outlierkit, revid.ai, Clipchamp, socialk.it, postiz, wordcounter.ai, boldlytype, youmind, pixaly, renderforest — channel description limit 1,000 chars (YouTube Data API documentation).
- 9to5Google, ppc.land, air.io — Oct 1, 2026 "Prioritizing original content on Shorts" (TeamYouTube community post).
- revid.ai, clyper.io, hollyland, vidrial — #Shorts tag not required.
- gbtimes, youseo, chapter-generator, aknmimm, tublify, digitash, pixotter, chefleez, hookspring — end screens/cards not supported on Shorts.
- iamcreator.io, ppc.land, maccus.fr — 13 Nov 2026 Studio update (Insights rename, Research tab, saved keywords retired on desktop).
- DigitalTreed (26 Oct 2026) — the 60-hashtag rule replaced the 15-hashtag rule in 2021 (Wayback copies).
- creatoressentials — pinned comments need Advanced access; handle change rules.
- gpc.fm, vidIQ, trackmedia, air.io — handle rules (quoting the YouTube Help handles page).
- sprizzy — Realtime vs daily Analytics lag.
- polytested, Clyper — YouTube search ranking inputs (quoting "How YouTube search works").
- creatorplaybook, minitool — upload defaults (quoting the YouTube Help page).
- nealschaffer — 45% Shorts Creator Pool share (Sept 2022 announcement).

### What was NOT verified in this study

- The YouTube Help pages for: handles (rules via secondaries), subtitles/captions upload, playlists, pinned comments, "How YouTube search works", "Set default upload settings", the verification-badge page, the original Sept 2022 Shorts revenue-share announcement, the official blog post of 10 Aug 2026 (Help page 12843009 was read live instead), and the TeamYouTube Oct 1, 2026 community post (reported convergently). Each is flagged in the text where it carries a claim.
