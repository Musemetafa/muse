# Facebook Page for The Quiz Teaser — Research

**Date:** 2026-11-28
**Scope:** Research only — no account, Page, or post was created. No browser task was run. Zero spend.
**Purpose:** The factory's third platform. Same videos as TikTok + YouTube, published as Facebook Reels, to test which platform performs best. The owner delegated the Page-vs-account choice to the factory.

**Evidence strength:** OFFICIAL = read live from a Meta/Facebook page in this session. OFFICIAL-2ND = a secondary source quoting an official Meta/Facebook page verbatim, read by that source in Oct–Nov 2026. PRACTITIONER-DATA = a practitioner source with data. PRACTITIONER-CLAIM = a practitioner claim without data. UNPROVEN = no usable source found. TOOL = the facebook_cli connector's own documentation (read live in this session).

**Headline findings**
1. **Page is the correct choice — confirmed.** A personal profile cannot run a brand (no ads, no Insights, 5,000-friend cap), and a second profile for the brand violates Meta's one-account rule. A Page is free, public, and unlocks Reels, scheduling, Insights, and monetization later.
2. **The 90-second split is the central operational fact.** In the Facebook app/web, Reels have NO length limit since June 2025 — our 90–147 s videos fit. Through Meta's Reels Publishing API (which scheduling tools AND the facebook-cli connector use), Reels are capped at **3–90 seconds**. Most of our videos exceed 90 s and cannot go through the API/connector.
3. **The AI label is REQUIRED on Facebook — unlike YouTube.** Meta's own help page lists "a reel narrated with a realistic AI-generated voiceover" as content that requires a label. Our Kokoro voiceover is exactly that. Every Facebook Reel must carry the label.
4. **Blocker #1: no Facebook account is linked.** `facebook-cli me` returned `{}` on 2026-11-28. Nothing can be done through the connector until the owner links a personal Facebook account. Page creation itself needs a browser/UI session — the connector cannot create a Page.

---

## 1. Page vs personal profile

| Question (Meta Business Help Center comparison) | Page | Profile |
|---|---|---|
| Business presence | Yes | No |
| Cost | Free | Free |
| Who can see the information | Public | Public or private |
| Performance data | Insights, Ads Manager, Meta Business Suite | None |
| Advertising | Yes | No |
| Recommended for | Businesses, brands, organisations, public figures | Individuals only |

- **Profiles are for people; Pages are for brands.** Meta's own comparison says profiles are best for personal use, not for businesses or organisations (OFFICIAL-2ND, via three guides citing Meta's Business Help Center, read Oct 2026).
- **A personal profile is required to create a Page.** Meta's help: "You must have a main profile to create a Page" (OFFICIAL-2ND). The profile is the admin behind the Page; visitors see the business, not the personal profile.
- **A second profile for the brand is not an alternative.** Meta's terms ask every user to create only one account, their own, for personal purposes; managing a Page is the named business use (PRACTITIONER-CLAIM citing Meta, Jan 2025). A profile also caps friends at 5,000 and cannot advertise or show Insights.
- **What a Page unlocks:** public presence anyone can follow; Reels; scheduling (Business Suite + API); Insights (per-Reel views, reach, retention — §5); ads later; monetization later (Content Monetization, invite-only — §6); multiple admins with separate access; action button; Messenger inbox for the business.
- **Verdict:** Page. The owner's delegation is confirmed by the research, not just assumed.

## 2. How a Page is created

**Steps (OFFICIAL-2ND — Meta Help Center "Create a Facebook Page", via guides checked Oct 2026):**
1. Log in to Facebook, click **Pages** on the left, then **Create Page** (or go to facebook.com/pages/create).
2. Select **Public Page**, click **Next**, then **Get Started**.
3. Add the **Page name** and **category** (an optional bio), click **Create Page**.
4. Add contact details, location and hours, click **Next**.
5. Add profile and cover photos, edit the **action button**, click **Next**.
6. Connect WhatsApp, or click **Skip**.
7. Invite friends, choose notification settings, click **Done**.
- Steps 4–7 can be finished later, but a Page with no picture and no details looks untrustworthy.

**What it needs:**
- A personal Facebook account (main profile) to create it from. A Gmail address works as the account email — Facebook accepts any email at signup (PRACTITIONER-CLAIM). The factory Gmail (t90194107@gmail.com) could be the account email if the owner creates/links the account with it — his decision; the account is a personal identity, so creating it is owner-only.
- **No phone verification or ID is required at creation** in Meta's published steps (OFFICIAL-2ND — no such step appears). Anti-abuse verification prompts for brand-new accounts are UNPROVEN; if one appears at creation, record it rather than assuming a rule.
- **Page type (Oct 2025):** creation now asks **Company vs Creator** first (PRACTITIONER-CLAIM). Choose **Creator** — content production and audience building is the Page's purpose.
- **Categories:** up to 3, chosen from Facebook's searchable suggestions; there is no fixed public list (PRACTITIONER-CLAIM). Recommendation: **Digital Creator** as the primary category (practitioner consensus for video creators; the category list also shows "Video Creator"). Whether category drives Reels distribution is UNPROVEN — no official statement says so; treat it as identity metadata, not a lever.
- **Page name rules (PRACTITIONER-CLAIM citing Meta's guidelines):** no "Facebook" or "Meta", no single generic word, no all-caps, no symbols, no "official" unless the Page truly is official. "The Quiz Teaser" passes all of these.
- **Username (facebook.com/TheQuizTeaser):** format is 5+ characters, letters/numbers/periods only (OFFICIAL-2ND). The old **25-like rule is gone** — a Page with zero likes can hold a username today (OFFICIAL-2ND — guide checked against Facebook's own help docs, July 2026; several other guides still quote the dead rule). What Facebook does still say: **newly created Pages may not be able to create a username immediately**, with no published waiting period (OFFICIAL-2ND). So try `TheQuizTeaser` at creation; if it is unavailable, record the exact message and retry after a few days — do not guess a fallback.
- **BLOCKER:** the connector cannot create a Page (no such command exists — TOOL). Creation needs a browser session signed in as the owner. And no Facebook account is linked at all yet (§7).

## 3. Facebook Reels specs — the 90-second split

### 3.1 Native posting (Facebook app / facebook.com / Business Suite composer): NO length limit
- June 17, 2025, Meta for Creators: "Facebook Reels won't have any length or format restrictions after this change" and "all videos on Facebook will be shared as reels" (OFFICIAL-2ND — quoted verbatim by five independent guides, read Oct–Nov 2026).
- Meta Business Help Center, "About Facebook Reels": "There is no minimum or maximum length requirement. Your reel can be any length of time you want" (OFFICIAL-2ND). The Help Center's September 2025 update: every video posted (except Stories and Live) is now a Reel.
- Recommended specs (OFFICIAL-2ND): .mp4, 1080p, H.264 or H.265, 24–60 fps. No official file-size cap is published for organic Reels.
- **Our videos fit natively:** 720×1280, 90–147 s, H.264+AAC, 30 fps. The app publishes no minimum resolution; 1080×1920 remains the recommendation for future masters (already the factory's rule from the YouTube research).

### 3.2 API posting (schedulers + the facebook-cli connector): 3–90 seconds HARD CAP
- Meta's Reels Publishing API (developers.facebook.com/docs/video-api/guides/reels-publishing): duration **3–90 seconds**; aspect ratio 9:16 (range 16:9–9:16); resolution 1080×1920 recommended, **540×960 minimum**; frame rate 24–60 fps fixed, progressive, 4:2:0; codecs H.264/H.265 (VP9/AV1 also supported); audio AAC-LC stereo, 48 kHz, ≥128 kbps; max **30 API-published Reels per 24 hours per Page**; a Reel shared as a Page Story max 60 s (OFFICIAL-2ND — the developer page itself returned HTTP 403 when I tried to open it directly, so this is second-hand; four independent guides read the same page in Sep–Nov 2026 and quote the same table, including error 1363128: "Reels duration must be between 3 and 90 seconds").
- **Consequence for the factory:** only videos of 90 s or less can be published or scheduled through the API/connector. Our catalogue is 82–147 s, so most videos exceed the cap and would be rejected with error 1363128. The ≤90 s videos (e.g. the 82 s explainer, the 88.7 s riddle round 7) can go through the connector; the rest must go through a native route (§4).
- **Captions:** Reels caption is widely reported as **2,200 characters** (PRACTITIONER-CLAIM — same as Instagram; Meta publishes no number). Post text is reported at 63,206 characters (PRACTITIONER-CLAIM). **Hashtags:** Meta publishes no cap; guides report 30 max and recommend 1–3 relevant tags (PRACTITIONER-CLAIM). Facebook folds post text after ~125 characters on mobile (PRACTITIONER-CLAIM) — the hook must lead. Our factory caption form (150–300 chars, 3–5 tags) fits the limits but should be trimmed to **1–3 hashtags** for Facebook, with the hook in the first ~125 characters.
- **Thumbnail:** Business Suite desktop has a Thumbnail step (pick a frame or upload an image); through the API a cover is a separate thumbnail upload of up to 10 MB, same aspect ratio as the video (PRACTITIONER-CLAIM). Our frame-0 title cards are the right thumbnails, same as YouTube.

## 4. Scheduling Reels

- **Meta Business Suite (free, official):** open Business Suite → **Create reel** → under **Post to**, select the Page → **Add video** → write the caption, pick a thumbnail → **Next** → choose **Share now / Schedule / Save as draft** → pick date and time → **Schedule**. Scheduled Reels live under **Content → Posts & reels → Scheduled**, where they can be edited, rescheduled, moved to drafts, or deleted (PRACTITIONER-CLAIM citing Meta's Business Help Center pages, read Oct 2026). A bulk uploader exists for Pages (PRACTITIONER-CLAIM).
- **Window:** **20 minutes to 29 days ahead** in Business Suite (PRACTITIONER-CLAIM — consistent across four guides; one source claims 75 days now for Instagram, UNVERIFIED for Facebook). The connector's own window for Page posts is **10 minutes to 29 days (696 hours)** ahead (TOOL). Scheduled posts keep their publish time; the connector can reschedule (up to the same window) or cancel a schedule (TOOL).
- **THE OPEN QUESTION — does Business Suite's Reel composer enforce the 90-second cap?** Sources conflict. SocialPilot and Predis state Business Suite only schedules Reels of 90 s or less. SchedPilot (Nov 2026) says "many accounts still hit a 90-second cap in Business Suite's Reel composer" and advises falling back to the app or an API scheduler. FutureTwe
...[truncated 10906 chars]