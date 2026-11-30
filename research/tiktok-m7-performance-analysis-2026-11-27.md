# M7 — Performance Analysis (re-scoped): the distribution decision tree

Module 7, D8/D10. Prepared 2026-11-27 ~19:45 UTC (loop run).
Status: PREP — the module's first deliverable. Format ranking is NOT part
of this deliverable and cannot start until distribution exists.

## 1. Why M7 is re-scoped

M7 was planned as performance analysis: read TikTok Studio, retention
curves, turn numbers into format decisions. That work is impossible at
n≈0. The account's 18 videos (EXP-001..018) were published 2026-11-22..27
and all deleted 2026-11-27 17:51 UTC on Mohamed's order, before any of
their measurement windows closed. Their verdicts read "deleted before
measurement" unless restored within 30 days (~2026-12-27); web-Studio
restore was NOT verified, so no restore is promised.

The only live video is EXP-019 (Two Truths and a Lie round 1, published
2026-11-27 18:51:30 UTC, video 7712925830590205207). At the 18:53 UTC
traffic read it sat at 0 views, minutes old — not a verdict.

So M7's first deliverable is the restudy
(`research/restudy-2026-11-27.md`) plus this decision tree. Format
ranking resumes only if distribution appears. (Restudy §5.13; LEARNING.md
M7 re-scope.)

## 2. What the numbers can and cannot say

- **Account-level For You 0% is a share of views, not impressions.**
  Per-video For You impressions are gated behind 100 views on web Studio
  and were never measured for any video. Never claim "0 impressions" —
  claim "0 For You views, impressions unmeasured". (Restudy §1, §5.1;
  OPERATIONS.md Rules.)
- **Own traffic is not signal.** Every view so far (9 video views, 23
  profile views, 6 likes at the last read) is verification traffic from
  the factory itself or Mohamed (tahefiz). A small rise after a check
  means the check happened, not that an audience arrived.
- **"Distribution exists" is defined as:** For You share > 0% of views
  AND a view count that cannot be explained by own verification traffic
  (own checks add ~1–5 views per check; a single-digit total is
  indistinguishable from own traffic). One organic-looking view is not
  proof; a sustained For You share across two consecutive reads is.
- **The 90-day For You window** (Newsroom, OFFICIAL-2ND) means a video
  can still be distributed weeks after publishing — a 0 at hour 1 or
  day 1 is not a final verdict. The 7-day window judges a format only
  if distribution exists; it never judges distribution itself.
- **The programme is unfalsifiable at n≈0.** With no views, no format,
  hook, caption, or voice claim can be tested. Every EXP-001..018
  hypothesis (H-SEO-1..4, hook variants, format comparisons) is
  UNJUDGED, not failed. (EXPERIMENT_LOG.md, Distribution section.)

## 3. The decision tree (adapted from restudy §5, Phase 3)

The restudy's Phase 3 was written for EXP-017/018 as the browser-profile
test. That test is VOID — both videos were deleted before the 19:45
read-out, so the browser-profile hypothesis can no longer be tested
that way. The tree below is the same logic applied to what actually
exists: EXP-019, the Two Truths probe (restudy Phase 3 option b,
executed on Mohamed's resume order 18:40 UTC).

### Read-out points

- **R1 — 19:45 run, 2026-11-27 (~1 h after publish):** first reach read
  on EXP-019. Minutes-old at the previous read; a 0 here is expected
  and proves nothing. Records: Studio Content (expect exactly 1 video,
  EXP-019), public page live, Analytics last 7 days, traffic sources.
- **R2 — 01:45 run, 2026-11-28 (~7 h after publish):** second read.
  Still early; a 0 here weakens nothing by itself, a non-zero For You
  share would be the first distribution ever recorded.
- **R3 — ~24 h after publish (2026-11-28 ~19:45 run):** the first
  read that can support a branch. EXP-017/018's intended ~24 h read
  never happened; EXP-019's is the substitute.
- **R4 — 7-day window close, 2026-12-04:** EXP-019 judged (needs
  ≥1,000 views; conditional on distribution existing).

### Branches

**Branch A — EXP-019 gains For You views (at R2/R3 or later).**
Distribution exists for the first time since the reset. Then:
- The format hypothesis (§2.3, content-ineligibility) weakens for the
  Two Truths format specifically — but one video cannot separate
  "this format works" from "the gate lifted for another reason".
  The next publish (a trivia or riddle round, the old formats) is the
  discriminating test: if it also gains reach, the gate lifted
  account-wide; if it stays at zero while Two Truths moves, the
  format hypothesis strengthens.
- The automation conflict (§3.1) remains on the record — reach
  returning does not erase it. Record it as such; do not claim the
  conflict is resolved.
- Resume the 3/day cadence with ~6 h spacing (sub-hour spacing stays
  FROZEN except on Mohamed's direct order, recorded as risk).
- M7's format-ranking work may begin, using EXP-019 as the first
  data point — one data point, not a verdict.

**Branch B — EXP-019 stays at 0% For You at R3 (~24 h) and beyond.**
The Two Truths probe also fails. Then the remaining hypotheses are:
- automation (§2.1) — strongest candidate, untestable within
  constraints;
- content-ineligibility (§2.3) — weakened but not dead (one format
  probe is n=1; Content Check Lite at the next upload is still the
  direct test);
- trust/region (§2.2/§2.4) — untestable within constraints.
The browser-profile hypothesis is already void (no read-out possible).
The honest options, in order, are the restudy's Phase 3 options:
- (a) **A 48–72 h publishing pause** (cooldown). Practitioner
  convention only — no official basis. Costs nothing, removes the
  automation signal for a period, and is the only lever that changes
  the *operating* pattern without needing the owner. If chosen,
  record it as an experiment with a defined end and a defined
  re-test (one video, then read traffic at +24 h).
- (b) already executed — the Two Truths probe. Its failure is data,
  not a reason to repeat it immediately.
- (c) **Escalate to Mohamed with the central bind stated plainly**
  (restudy §4): the factory operates the account in a way TikTok
  prohibits; no compliant publish path exists within the current
  constraints; the decision to continue or pause is his. Present the
  options without promising that any of them will restore reach.
  **Do not present:** a fresh account (forbidden by TikTok), manual
  phone operation (rejected permanently), his computer/phone
  (closed), the developer key (rejected), an emulator or cloud phone
  (impossible / rule-violating).
- **Whatever the outcome, do not delete videos as a "reset".**
  (Restudy §6: no official benefit, destroys evidence, the 90-day
  window, search/profile presence, and future appeal options.)

### What must NOT happen at any branch

- Do not publish a second video on the same day as EXP-019 without a
  decision: the 3/day ramp resumes only on Branch A, and only from the
  next scheduled run.
- Do not re-run the EXP-017/018 traffic re-check: the videos are gone.
- Do not duplicate round-7 production: prototype-7/ is complete
  (trivia r7, riddle r7 published as EXP-017/018 and deleted;
  two-truths round 1 published as EXP-019). The next production round
  (round 8) is produced only when the tree says to publish again.
- Do not claim a verdict from a minutes-old or hours-old read.

## 4. The 19:45 read (R1) — DONE 2026-11-27 ~19:47–19:50 UTC

Evidence: `~/workspace/tiktok-session/verify-exp019-1945/` (check-status.json,
check-public.json, traffic-check.json, screenshots, NOTES.md). Read-only;
nothing published, deleted, liked, or changed. Three fresh-browser
launches from profile3 (copies of the 18:51 check scripts, OUT dir only
changed; all already carried the TZ America/New_York override).

- **Studio Content (19:47:36 UTC):** exactly 1 row — video 7712925830590205207
  (EXP-019) only; `new_ids = [7712925830590205207]`; none of the 18 deleted
  EXP-001..018 IDs appear. Caption exact, Public, posted "27 Nov, 1:51 pm"
  (NY = 18:51 UTC), duration 02:26, row counts 0/0/0. No unsaved-draft
  banner on the upload page.
- **EXP-019 public page (19:48:18 UTC):** caption exact, "Creator labelled
  as AI-generated" present, "57m ago", counts 0/0/0. (The verification
  browser's own playback at 00:22/02:26 did not register as a view.)
- **Analytics, last 7 days (~19:49 UTC):** IDENTICAL to the 18:53 baseline
  — zero movement in ~1 hour: video views 9, profile views 23, likes 6,
  comments 0, shares 1, $0.00; Personal profile 100%, For You 0%,
  Following 0%, Search 0%, Sound 0%; search queries no data; per-video
  analytics "No top posts". All totals remain residual from the deleted
  videos.
- **EXP-001 spot-check:** public URL returns "Video currently
  unavailable" — deleted videos stay dead.
- **Minor observation:** left-nav Messages badge read 4 at 19:48 vs 3 at
  18:53 — an unread notification-count change; nothing was opened or
  acted on (read-only run). Not treated as signal.
- **Verdict:** EXP-019 LIVE, account holds exactly ONE video, For You
  still 0% at ~1 h. This is NOT a branch trigger — a 0 at ~1 h is
  expected (see §3). No challenge, CAPTCHA, or login redirect at any
  point. Next read-out: R2 at the 01:45 run (2026-11-28, ~7 h after
  publish); the first branch-capable read is R3 at ~24 h.

## 4.1. The 01:45 read (R2) — DONE 2026-11-28 ~01:48–01:51 UTC

Evidence: `~/workspace/tiktok-session/verify-exp019-r2/` (check-status.json,
check-public.json, traffic-check.json, screenshots, NOTES.md). Read-only;
nothing published, deleted, liked, or changed. Three fresh-browser
launches from profile3 (copies of the _1945 scripts; OUT dir only changed;
EXP-020 ID/caption added; all carry the TZ America/New_York override).
Relay proxy was dead at run start (pid gone, nothing on 18081) —
ensure_relay() restarted it inside the first script.

- **Studio Content (01:48:37 UTC):** exactly 2 rows — EXP-020
  (7713019135738907926, "27 Nov, 7:53 pm", 02:13, 1/0/0) + EXP-019
  (7712925830590205207, "27 Nov, 1:51 pm", 02:26, 0/0/0). Both captions
  exact, both Public, no unsaved-draft banner; none of the 18 deleted
  IDs appear. The 1 view on EXP-020's row is own verification traffic
  (the publish script's + this run's playback) — NOT audience signal.
  The account-level Analytics total did NOT move (still 9): row count
  and overview total are recorded unreconciled, neither claimed as the
  total.
- **Public pages (01:49:30 UTC):** EXP-019 caption exact + AI label,
  "6h ago", 0/0/0; EXP-020 caption exact + AI label, "56m ago", 0/0/0.
  EXP-001 spot-check still dead. Nav badges unchanged from R1
  (Messages 4, Activity 2).
- **Analytics, last 7 days (01:50:35 UTC):** IDENTICAL to the R1
  baseline — video views 9, profile views 23, likes 6, comments 0,
  shares 1, $0.00; Personal profile 100%, For You 0%, Following 0%,
  Search 0%, Sound 0%; search queries no data; per-video analytics
  "No top posts". Zero movement in ~6 h.
- **Verdict:** EXP-019 LIVE, EXP-020 LIVE, account holds exactly TWO
  videos. For You still 0% at ~7 h (EXP-019) / ~1 h (EXP-020). This is
  NOT a branch trigger — a 0 at R2 weakens nothing by itself (§3).
  No challenge, CAPTCHA, or login redirect at any point. Next read-out:
  R3 at ~24 h (2026-11-28 ~19:45 run), the first branch-capable read.
  Gap: the YouTube R1 for EXP-020 (~01:58 UTC) was NOT done — the
  YouTube batch-3 browser task was still running in the cloud browser
  (one browser job at a time); the 07:45 run does the YouTube R2 read
  (~07:58) and notes the missed R1.

## 4.2. The 07:45 read (R2.5) — DONE 2026-11-28 ~07:47–07:50 UTC

Evidence: `~/workspace/tiktok-session/verify-exp019-0745/` (traffic-check.json,
engagement-followup.json, engagement-followup2.json, screenshots 01–11).
Read-only; nothing published, deleted, liked, or changed. One fresh-browser
launch from profile3 for the traffic read (check_traffic_exp019_0745.py, TZ
America/New_York override) + two follow-up launches to identify the new
engagement. Relay proxy was already running.

- **Studio Content (07:48 UTC):** exactly 2 rows — EXP-020 (02:13, "27 Nov,
  7:53 pm", Public, 2/1/2) + EXP-019 (02:26, "27 Nov, 1:51 pm", Public,
  1/1/1). Both captions exact, both Public, no draft banner; none of the 18
  deleted IDs appear.
- **Public pages (07:49 UTC):** EXP-019 caption exact + AI label, "13h ago",
  1/1/1; EXP-020 caption exact + AI label, "6h ago", 1 like / 2 comments /
  1 save.
- **Analytics, last 7 days (07:47 UTC):** IDENTICAL to the R1/R2 baseline —
  video views 9, profile views 23, likes 6, comments 0, shares 1, $0.00;
  Personal profile 100%, For You 0%, Following 0%, Search 0%, Sound 0%;
  search queries no data; per-video analytics "No top posts". Row counts and
  overview total are again unreconciled (rows show 3 comments, overview
  shows 0) — neither claimed as the total.
- **Engagement identification — the new counts are NOT audience signal.**
  The Activity page (opened ~08:02 UTC; badge fell 7 → 1 after opening)
  shows ALL of it is tahefiz, Mohamed's own account: 3 comments ("@USA",
  "@USA TODAY @Travel USA🇺🇸 @USA🗽🇺🇸", "@Lunar Stories @Deep Time @Sara
  @Q", all ~3h ago) + 2 likes, ~3h ago. The comments are @-mentions, not
  quiz scores. No audience interaction exists on either video.
- **NEW system notification (Activity):** "TikTok: You were recently active
  in the United States, so we'd like you to confirm your account region. If
  you're a United States resident, update your region in settings." First
  seen now — absent at the 2026-11-27 17:17 preservation capture. NO action
  taken: region stays UK, untouched, per Mohamed's standing rule. The
  notice is evidence TikTok detected US activity from the session; it is
  not, by itself, evidence of a restriction.
- **YouTube R2 (EXP-020, ~07:48–07:50 UTC, cloud browser task):** Short
  gRV-BoTXk28 plays, thumbnail still the title card. Views 14 (Studio
  Analytics; 13 on Content → Shorts — lagging), 0 likes, 0 comments, 0
  shares, 0 subs, 0 views in the last 60 min. Traffic: Shorts feed 100.0%;
  search 4 impressions, 0% CTR, 0 views. Retention 42.9% stayed / 57.1%
  swiped away. Watch-time numbers internally inconsistent (avg view 0:47
  overview vs 43:37 engagement tab) — unreliable/processing, re-read at R3.
  First paired-test signal: the same video that gets 0% For You on TikTok
  IS being shown in the Shorts feed on YouTube — but the 14 views include
  own verification playback and the numbers are still processing; no
  platform verdict before 3 paired videos. YouTube R1 was missed (batch-3
  task busy); R2 is the first YouTube read.
- **Dailymotion playback (same cloud task, ~07:50 UTC):** STILL FAILING,
  ~5.5 h after upload — EXP-020 (xc0nf6a) and EXP-019 (xc0ngpu) both show
  "Unable to play media" / "Playback error" on the public page AND Studio
  preview. Durations show correctly, AI label ON, "Monetized" tag present,
  schedules correct. The "still encoding" hypothesis is now weakened; no
  explicit encoding status is shown. MUST re-check at the 13:45 run before
  the 17:00 publish.
- **Verdict:** EXP-019 LIVE, EXP-020 LIVE, account holds exactly TWO videos.
  For You still 0% at ~13 h (EXP-019) / ~7 h (EXP-020). NOT a branch
  trigger. No challenge, CAPTCHA, or login redirect. Next read-out: R3 at
  ~24 h (2026-11-28 ~19:45 run), the first branch-capable read.

## 4.3. The 19:45 read (R3) — DONE 2026-11-28 ~19:47–19:54 UTC

Evidence: `~/workspace/tiktok-session/verify-exp019-r3/` (traffic-check.json,
check-status.json, engagement-followup2.json, screenshots, traffic-run.log,
status-run.log, public-run.log, engagement-run.log). Read-only; nothing
published, deleted, liked, or changed. Four fresh-browser launches from
profile3 (copies of the 07:45/R2 scripts, OUT dir changed to
verify-exp019-r3; all carry the TZ America/New_York override). Relay proxy
was already running at run start (no restart needed).

- **Studio Content (19:47:46 UTC):** exactly 2 rows — EXP-020
  (7713019135738907926, "27 Nov, 7:53 pm", 02:13, Public, 4/1/2) +
  EXP-019 (7712925830590205207, "27 Nov, 1:51 pm", 02:26, Public, 1/1/1),
  both captions exact, both Public, no draft banner, none of the 18
  deleted IDs appear. Independent status check (fresh browser) confirmed
  the same 2 IDs and both captions. EXP-020's row views moved 2 → 4
  since R2.5 — own verification traffic (this run's and the 07:45
  follow-up's playback), NOT audience signal; EXP-019's row is unchanged
  at 1/1/1.
- **Analytics, last 7 days (~19:47 UTC):** video views 10 (was 9),
  profile views 31 (was 23), likes 6 (unchanged), comments 0, shares 1,
  $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%,
  Sound 0%; search queries no data; per-video "No top posts". The +1
  view / +8 profile views are own verification traffic — the account
  total and the row counts remain unreconciled (recorded as-is, neither
  claimed as the total).
- **Public pages (independent check):** both captions exact + "Creator
  labelled as AI-generated" present. EXP-019 "1d ago", EXP-020 "18h ago".
- **EXP-001 spot-check:** the public script's spot-check hit a 90 s page
  load timeout on the deleted EXP-001 URL (transient — the script's main
  checks had already passed). Retried immediately with a fresh launch
  (domcontentloaded): "Video currently unavailable" confirmed — EXP-001
  stays dead, as at R1/R2/R2.5.
- **Engagement / Activity (~19:52 UTC):** NO new engagement since R2.5.
  The Activity page shows the same tahefiz entries only (3 @-mention
  comments + 2 likes, now ~15 h ago) — Mohamed's own account; no audience
  signal anywhere. The system notification about confirming the account
  region after US activity is still present; NO action taken, region
  stays UK untouched per his standing rule. Nav badges unchanged
  (Messages 4, Activity 7 — Activity was already 7 at 07:45).
- **Verdict: BRANCH B TRIGGERED.** EXP-019 stays at 0% For You at ~24 h
  (EXP-020 at ~19 h). The Two Truths probe also fails — n=1 for the
  format, but the distribution gate is unchanged across 2 live videos,
  2 formats, ~24 h. The browser-profile hypothesis is already void; the
  remaining hypotheses are automation (§2.1, strongest, untestable
  within constraints), content-ineligibility (§2.3, weakened but not
  dead — Content Check Lite still untested), trust/region (§2.2/§2.4,
  untestable within constraints). No challenge, CAPTCHA, or login
  redirect at any point.
- **DECISION (this run, Branch B option (a)):** a 72-hour publishing
  pause, measured from the last publish (EXP-020, 2026-11-28 00:53 UTC),
  so NO TikTok publish before 2026-12-01 00:53 UTC. Recorded as an
  experiment with a defined end and a defined re-test: round-8 production
  during the pause (Nov 30 19:45 run, old formats — trivia + riddle), and
  the re-test publish (trivia round 8, EXP-021) at the 2026-12-01 01:45
  run, with its traffic read at +24 h (Dec 2 01:45 run). The pause is a
  test, not a fix — practitioner convention only, no official basis — and
  it changes only the operating pattern; it does not resolve the
  automation conflict, which stays on the record. Branch B option (c)
  (escalate the central bind to Mohamed) is folded into the next natural
  message to him: the bind is stated plainly — no compliant publish path
  exists within the current constraints — without promising the pause or
  any option will restore reach. Do NOT delete videos as a "reset"
  (restudy §6). The 3/day ramp resumes only on Branch A, from the next
  scheduled run after reach returns. EXP-019's 7-day window still closes
  2026-12-04 (R4); the pause does not stop the reads.
- **What the pause does NOT stop:** YouTube scheduled uploads continue
  (already scheduled; uploading to YouTube is not TikTok automation);
  the Dailymotion support contact (running this run) continues; the
  Facebook warmup cron continues on its own cadence; EXP-019/020 reads
  continue at every loop run.

## 5. Remaining Phase 2 tests, in order (restudy §5, Phase 2)

These are the tests that can still be run. None requires a publish
except where noted; all are read-only or part of the normal publish flow.

1. **Content Check Lite at the next upload** — the falsifier for §2.3.
   If the check appears after file selection, run it and record the
   result verbatim. If it flags the content, §2.3 strengthens
   decisively; if it passes, §2.3 weakens. If it never appears, record
   that it did not appear — do not claim it was run. Never attempted
   before.
2. **Per-video ineligibility grep for EXP-019** — the 2026-11-25
   diagnostics grepped EXP-001..007 only, and EXP-008..018 are deleted.
   Run the same keyword grep over EXP-019's per-video analytics page
   and record zero hits or the exact text of any hit.
3. **CSI read from profile3** — the first CSI read (2026-11-24) hit a
   login wall from the old profile/session. Attempt it from profile3.
   If it succeeds, validate M6's 12 topic phrases (all currently
   UNEVIDENCED in CSI). If it fails the same way, the phrases remain
   UNEVIDENCED and no new round is built on unvalidated phrases until
   the read succeeds.
4. **Re-read Studio → Monetization** (last read 2026-11-22, 5 days
   stale) and record the current state verbatim, including any reason
   stated. At the same visit, determine the account type (Personal vs
   Business) if any web surface states it; if no web surface states
   it, record that it is undeterminable from web and the item stays
   open.
5. **Manage Keywords recording** — after each publish, record what was
   entered and any result observed. If after three publishes there is
   no observable result, the step is dropped from the checklist or kept
   only as a recording step.

## 6. Measurement protocol for EXP-019 (the only live experiment)

- **Window:** published 2026-11-27 18:51:30 UTC; judged 2026-12-04
  (7 days; needs ≥1,000 views; conditional on distribution existing).
- **Reads:** every loop run while EXP-019 is the only video (traffic
  sources + totals), plus a per-video read at R3 (~24 h).
- **Success criterion (distribution):** For You share > 0% with a view
  count beyond own verification traffic, sustained across two
  consecutive reads (see §2).
- **Success criterion (format):** ≥1,000 views by 2026-12-04 with
  completion/retention readable — only then do hook/format comparisons
  against EXP-011/012 (the pre-deletion controls) become meaningful,
  and even then the comparison is confounded by the deletion (the
  controls' windows never closed).
- **Failure criterion:** 0% For You at R3 and at the 7-day close, with
  Content Check Lite passed or not run — then Branch B applies.
- **Honest limits:** one video, one format, one account, n=1. No
  claim about trivia/riddles/facts formats can be drawn from EXP-019
  alone. No revenue forecast — TikTok publishes no RPM, and Creator
  Rewards is Ineligible (last read 2026-11-22, stale — see §5.4).

## 7. Sources

- `research/restudy-2026-11-27.md` (§1–§7, Appendices A–C) — the
  distribution analysis this module builds on. All official TikTok
  pages cited there were read live 2026-11-27; the automation
  prohibition is Community Guidelines, Integrity and Authenticity,
  2025H2 version.
- `factory/EXPERIMENT_LOG.md` — Distribution section (§5.7) and the
  EXP-019 entry.
- `factory/LEARNING.md` — M7 re-scope (§5.13 note).
- STATE.md item 22 (current plan) — the 19:45 run's orders.
- Evidence for the R1 read: `~/workspace/tiktok-session/
  verify-exp019-1945/` (filled by the verification run).
- Evidence for the R2 read: `~/workspace/tiktok-session/
  verify-exp019-r2/` (filled by the 01:45 loop run, 2026-11-28).

## 8. What this document does NOT do

- It does not rank formats, hooks, or voices. There is no audience
  data to rank with.
- It does not promise when or whether reach will appear.
- It does not reopen the closed options (fresh account, manual phone
  operation, his computer, developer key, emulator/cloud phone).
- It does not authorise a publish, a pause, or an escalation — those
  are decided by the tree's branches and, for Branch B option (c) and
  any pause, by Mohamed.
