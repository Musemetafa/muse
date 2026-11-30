# Run Log

One line per run: date, what it did, what it proved or failed, what it left
for the next run. Newest at the bottom.

- 2026-11-22 ~02:30 UTC — Setup run. Created goal `مصنع الفيديو`, wrote
  OPERATIONS.md and STATE.md, started the deep inspection of OpenFilm,
  Kokoro-82M, and faster-whisper (delegated), set up the cron loop
  (video-factory-loop every 6h + one-off test run). Proof pending: test run
  firing, state resumption, push approval behavior.
- 2026-11-22 ~02:43 UTC — Deep inspection finished (delegated worker).
  Report written; voice-to-verify pipeline proven on CPU (Kokoro RTF 2.67,
  faster-whisper tiny.en RTF 0.20, WER 0.000 both); OpenFilm render
  unproven, approval requested from Mohamed. State updated; report and
  state pushed with this run.
- 2026-11-22 ~02:45 UTC — Mohamed approved the OpenFilm render test.
  Test started (delegated worker): npm install + Chromium download +
  minimal render with --workers 1.
- 2026-11-22 ~02:50 UTC — Render test FAIL, blocked by an execution-risk
  gate (not by OpenFilm). npm install passed (1m44s, exit 0, 178
  packages); no OpenFilm command ran, no Chromium downloaded, no render.
  Retry ready if Mohamed confirms explicitly. State updated; report and
  state pushed with this run.
- 2026-11-22 ~02:52 UTC — Mohamed confirmed explicitly ("نعم، واصل رغم
  التحذير") to proceed despite the warning. Retry started (delegated
  worker): Chromium download + minimal render with --workers 1.
- 2026-11-22 ~02:57 UTC — Render test retry PASS. OpenFilm renders on
  this CPU-only VM: 720x1280, 6.000000 s, 180 frames, 30 fps; 34.1 s
  first render, 28.7 s rerun, byte-identical. Rule: stop Studio after
  each render (2 node processes, ~216 MB, port 4747). State updated;
  report and state pushed with this run. Next: Factory Test 2.
- 2026-11-22 ~03:00 UTC — Loop test run (video-factory-loop-test).
  Scheduler fired ~02:57 UTC (scheduled 03:00). Resumed from STATE.md:
  recorded next step was the OpenFilm render-test retry, which had just
  PASSED at 02:57 (delegated worker). Deep-inspection report verified
  done; its three recommendations (OpenFilm INTEGRATE conditional, Kokoro
  ADOPT, faster-whisper ADOPT as-is) were already in STATE.md Decisions
  — verified, stale "render unproven" wording fixed. Repo root listing
  verified against the local record (remote head cdb1d069; README,
  OPERATIONS, STATE, RUNLOG, audit/, factory-test-1/, research/ all
  present). Correction: the 02:57 line's "pushed" claim was unverified —
  remote head was still cdb1d069 when checked ~02:58 UTC, so the PASS
  report and state were local-only until this run's push. This run pushes
  STATE.md, RUNLOG.md, and the updated render-test report; push outcome
  recorded in the run report. Next: Factory Test 2.
- 2026-11-22 ~07:50 UTC — Loop run (video-factory-loop, scheduled
  07:45). Factory Test 2 PASSED: code-computed motion (slide/grow/
  bounce), 720x1280 30 fps 6.0 s 180 frames, byte-identical reruns
  (SHA256 9f3d5325...), no black/frozen/silence, motion measured at
  frame level (0/59 zero-change pairs in scene 3). Two bugs found and
  fixed: stdin-close crash in render2.py; /tmp wiped mid-run — outputs
  now written to the workspace, lesson recorded in STATE.md and
  OPERATIONS.md. Render ~5.5 s. Next: opportunity/niche discovery
  against the six evidence criteria. Push outcome recorded below.
- 2026-11-22 ~07:55 UTC — Push attempt FAILED to land (same run).
  Snapshot push (OPERATIONS.md, STATE.md, RUNLOG.md,
  factory-test-2/REPORT.md, render2.py, script2.json) interrupted by
  a service restart while running; remote head verified still
  bfbaf20f, no approval pending. Not retried per loop rules; recorded
  as blocker "push pending approval" in STATE.md. All Test 2 evidence
  is saved locally in ~/workspace/muse-repo/; next run retries the
  push from the saved manifest.
- 2026-11-22 ~11:25 UTC — Repair: the Factory Test 2 push that the 07:45
  loop run could not land (push-files interrupted by a service restart)
  was retried from the saved manifest and landed as e9017a06 (approved
  during the call; verified by reading the remote repo). Blocker cleared.
  Next: opportunity/niche discovery at the 13:45 UTC run.
- 2026-11-22 ~13:50 UTC — Loop run (video-factory-loop, scheduled
  13:45). Niche discovery desk research DONE (three delegated reports:
  demand evidence, stack fit with 10 ideas per format, commercial
  viability/policy — all cited, no invented numbers). Ranked shortlist
  synthesized in research/niche-discovery-2026-11-22.md: prototype
  trivia/quiz and riddles/puzzles first; facts and explainers second
  wave; motivational and storytime out. Design rule: every prototype
  60+ s with narration + motion + captions (Creator Rewards excludes
  text-only). Next: build the first prototype videos + define the fair
  comparison method before any success judgement. Push outcome recorded
  below.
- 2026-11-22 ~13:52 UTC — Push LANDED as f7aefad5 (approved during the
  call; remote head verified). Snapshot: STATE.md, RUNLOG.md, and the
  four niche-discovery reports. Sync record updated (8 entries).
- 2026-11-22 ~13:57 UTC — Mohamed asked why the prototypes wait until
  19:45; nothing blocks them, so the build started immediately (out of
  schedule, delegated worker): trivia quiz round + riddle round, 60+ s
  each, Kokoro narration (af_heart provisional), motion + captions.
- 2026-11-22 ~14:15 UTC — Prototype videos DONE, both PASS (built early at
  Mohamed's request, not waiting for 19:45): trivia quiz round 90.41 s,
  riddle round 92.29 s, 720x1280 30 fps, Kokoro af_heart (provisional),
  motion + word-timed captions, byte-identical reruns, no black/frozen/
  silence. Fair comparison method written in prototype-1/REPORT.md.
  Next: Mohamed's evaluation; audience-test route needs his assignment
  (Muse does not publish to TikTok).
- 2026-11-22 ~14:41 UTC — Mohamed corrected the framing: fixing the two
  prototype videos is NOT the goal. The safe zone and icons/animation
  are deeper — permanent factory capabilities. Work redirected: build a
  safe-zone layout system with an automated check + an original
  icon/micro-animation library as reusable components; re-render the
  prototypes with them only as the first proof.
- 2026-11-22 ~15:07 UTC — Factory design rules DONE, both PASS: safe-zone
  layout system + automated checker (factory/layout.py) and original
  icon/micro-animation library (factory/icons.py) built as permanent
  components; DESIGN_RULES.md written. Proof: both prototypes re-rendered
  as v2 (trivia 90.41 s, riddle 92.29 s), checker PASS on all frames,
  byte-identical reruns. The checker caught 3 real defects eyeballing
  missed. Next: Mohamed's evaluation of the v2 videos.
- 2026-11-22 ~15:22 UTC — New phase from Mohamed: a dedicated TikTok
  account will be the factory's real testing ground, run as a commercial
  monetized project (audience + sustainable income, not views alone).
  Experiment system being prepared before it arrives (protocol +
  TikTok connection research). Standing rule recorded: monetization
  status is stated truthfully — currently NO account exists, status
  UNKNOWN; never claim monetization or revenue without evidence.
- 2026-11-22 ~15:28 UTC — Experiment system DONE: factory/EXPERIMENTS.md
  (protocol + log format) and research/tiktok-connection-2026-11-22.md
  (legitimate connection options, cited). Manual publishing recommended
  first; API Upload (draft) in parallel; Direct Post likely to fail
  TikTok's intended-use audit for a single-account internal tool.
  Analytics: Display API for counts, TikTok Studio (human read) for
  completion/monetization. EXP-001 trivia vs EXP-002 riddles defined.
  Waiting on Mohamed's handover of the dedicated account.
- 2026-11-22 ~15:30 UTC — Correction from Mohamed: the factory has NO
  proven professional expertise yet in TikTok, SEO, audience
  understanding, or competitive content creation, and must not pretend
  otherwise or manage the account on incomplete knowledge. First
  responsibility is becoming a professional, with no ceiling. Learning
  program being built (curriculum + Module 1: TikTok mechanics, SEO,
  policies, monetization from the latest official sources), with source
  discipline and a learning loop that turns knowledge into capabilities.
- 2026-11-22 ~15:34 UTC — Learning program Module 1 DONE:
  factory/LEARNING.md (curriculum, level NONE in all 10 domains,
  source discipline, 10-module queue) and
  research/tiktok-mastery-1-2026-11-22.md (TikTok mechanics, discovery,
  SEO, policies, monetization from TikTok's own pages; claims tagged
  official/practitioner/unproven). Confirmed: followers are not a
  direct For You factor; finishing a longer video is the strongest
  named signal; search value is a paid metric. Rules adopted:
  completion deciding, AI label mandatory, 60 s minimum, no volume
  strategy. Next: M2 retention science + hooks.
- 2026-11-22 ~15:38 UTC — Second correction from Mohamed: the listed
  domains are a starting point only, not a map and not a boundary. The
  learning program must be self-expanding — able to rediscover itself,
  with a permanent discovery protocol (horizon scanning, cross-domain
  linking, unfamiliar-idea probes, re-audit triggers) and a discovered-
  domains log. No list or guidance is a ceiling. Restructuring
  LEARNING.md and running the first horizon scan beyond the 10 domains.
- 2026-11-22 ~15:43 UTC — Learning program RESTRUCTURED into open
  discovery (LEARNING.md 354 → 825 lines): open-ended principle,
  discovery protocol, open queue, discovered-domains log. Scan 1
  (research/discovery-scan-1-2026-11-22.md, 13 candidates) grew the
  queue 10 → 17 modules. Surprises: curiosity can hurt nearby memory
  (2024 npj study — post-reveal dead zone); the factory has no audio
  layer (fix: −14 LUFS spec, FFmpeg ebur128 check, free CC0 SFX);
  Series-linked videos do not earn Creator Rewards (adopted
  constraint, to re-verify officially). New domains at NONE —
  hypotheses, not knowledge. Next: M2 retention + hooks.
- 2026-11-22 ~15:47 UTC — New level from Mohamed: independent
  competitive-advantage discovery. Not learning named fields only, but
  a continuous ability to discover what neither he nor the factory
  knows, acquire it, test it, turn it into real advantage. Building
  factory/ADVANTAGE.md (per-account diagnosis, gap discovery without
  copying winners, asset metrics not views, operational independence,
  self-evaluation, benchmarking against the strongest with comparable
  legitimate evidence, asset protection) + factory/ACCOUNT_DIAGNOSIS.md
  template. Escalation only when an action legally or technically
  requires the account owner.
- 2026-11-22 ~15:49 UTC — Browser location verified before account
  creation: the cloud browser appears from Fes, Morocco (IP
  104.29.199.94, Africa/Casablanca), NOT the US — the VM's own egress
  (New York) is different. An account created here would likely
  register as Morocco-based and likely not be eligible for Creator
  Rewards. Browser left open on the TikTok signup page, nothing
  entered. Creation blocked on Mohamed's decision.
- 2026-11-22 ~15:50 UTC — Competitive-advantage discovery DONE:
  factory/ADVANTAGE.md (646 lines) + factory/ACCOUNT_DIAGNOSIS.md
  (198 lines, 12-section template). Core rule: no strategy before
  diagnosis; no strategy transfers between accounts by assumption.
  Current status honestly NONE: 0 accounts diagnosed, 0 competitors
  observed, 0 benchmarks, 0 proven gaps. Morocco browser-location
  fact recorded in both files. First change it makes: the trivia vs
  riddle comparison is a learning instrument about the account, not a
  strategy from the account's data, until the account's own numbers
  speak.
- 2026-11-22 ~15:56 UTC — Mohamed is registering a clean British
  TikTok account in his own browser and will hand it over. Rule: no
  assumption from "British" beyond the registration-country fact (UK,
  verified from the account on handover). Access protocol being built
  (factory/ACCOUNT_ACCESS.md): official surfaces only, OAuth, token
  hygiene, rate limits, human-in-the-loop publishing — no evasion.
  Cloud browser signup window closed.
- 2026-11-22 ~15:58 UTC — Account access protocol DONE:
  factory/ACCOUNT_ACCESS.md (429 lines). Legitimate surfaces only;
  evasion is itself a detection signal; the factory never pretends to
  be a human and never signs in as the user; a restriction is
  information, not an obstacle to route around. On handover: verify
  identity via official authorization, read Studio → Monetization,
  run the per-account diagnosis. Waiting on Mohamed's handover of the
  British account.
- 2026-11-22 ~16:30 UTC — Learning Module 2 DONE (retention science +
  hooks), built in the proactive research run ahead of the 19:45 loop
  run: research/retention-hooks-2026-11-22.md + factory/HOOKS.md (8
  hook patterns) + factory/DESIGN_RULES.md Rule 3 + LEARNING.md
  (D5/D6 NONE → LEARNING, queue row 2 done). Next module: M3
  curiosity-gap & retrieval-practice science. v2 prototypes unchanged
  (control). GitHub push of the new files NOT done in this run —
  push needs Mohamed's approval card, as before.
- 2026-11-22 ~17:38 UTC — Account CREATED: @TheQuizTeaser ("The Quiz
  Teaser", bio exactly as decided), verified live, 0/0/0. Registered
  with Google, no password — not a problem: the factory never signs in
  as the user. Access: manual publishing now; Login Kit OAuth later
  via a developer app. Brand decided and checked (BRAND.md).
- 2026-11-22 ~17:40 UTC — CORRECTION from Mohamed: manual publishing
  was the wrong idea — it makes him the daily publisher, opposite of
  the agreement (he hands over the account, the factory operates it).
  Developer app + Login Kit OAuth setup started now (browser task);
  Mohamed's only step will be a one-time authorization tap.
- 2026-11-22 ~17:42 UTC — Mohamed REJECTED the API-key/developer-app
  route ("we will not publish with the key"). Developer-app task
  stopped; no code used, nothing created. Handover now: Mohamed logs
  into TikTok himself in the Muse cloud browser; the factory operates
  the account from that logged-in session. Browser redirected to
  tiktok.com/login for his takeover.
- 2026-11-22 ~17:47 UTC — Handover solution found by Mohamed: he will
  hand over the TikTok session cookies exported from his own logged-in
  browser, instead of a manual login in the Muse cloud browser. No
  password involved. Awaiting the cookie export; will load into the
  cloud browser session and verify the login.
- 2026-11-22 ~17:55 UTC — Mohamed: cookies delivered; loading them is
  the factory's problem — he intervenes only if the cookies
  themselves are faulty. Browser task instructed to install
  Cookie-Editor itself and import the JSON (fallback: DevTools
  Application → Cookies). (Also: background consolidation had dropped
  the 17:40 manual-publishing correction from MEMORY.md; restored.)
- 2026-11-22 ~17:59 UTC — Cookie load FAILED in the cloud browser:
  Cookie-Editor IS installed (v1.13.0) but its popup and DevTools
  cannot be opened by the browser agent (toolbar not visible,
  shortcuts dead). Cookies NOT loaded; tiktok.com still guest. Next
  attempt: open the extension popup directly via its
  chrome-extension:// URL. Fallback if that fails: run a browser on
  the VM itself (Playwright/Chromium) and load the cookies there.
  No user action asked.
- 2026-11-22 ~18:00 UTC — Cloud-browser cookie route EXHAUSTED:
  chrome-extension:// and chrome:// navigation refused (http/https
  only); toolbar/DevTools unreachable by the browser agent. Cookies
  still not loaded. Fallback started: local browser on the VM
  (Playwright + Chromium, cookies via CDP) — delegated to a subagent,
  no user action. If that fails, the only remaining step is the user
  importing the cookies himself via takeover.
- 2026-11-22 ~18:30 UTC — Cookie test result: all 27 cookies loaded
  into local Chromium (Playwright 1.65.2, headed under xvfb, relay
  proxy 127.0.0.1:18081), but TikTok rejected the session: guest
  state, Studio/upload redirect to login, no CAPTCHA/challenge.
  Most plausible cause: UK account from a new device/IP (Morocco
  datacenter egress). Retrying the same cookies will not change it.
  Profile picture confirmed set. Evidence: tiktok-session/.
  Mohamed asked whether the local browser is detection-proof or
  superior to TikTok detection — answered honestly: no, it is a real
  Chromium but automation leaves traces, and TikTok already refused
  this session; no stealth is used.
- 2026-11-22 ~18:37 UTC — Correction to cookie-test diagnosis: the
  local browser egress is NOT Morocco. Measured 18:37 UTC: relay
  104.29.197.209 Seattle, US; VM direct 104.29.197.208 Seattle, US.
  Egress pool rotates (New York 15:48, Seattle 18:37). Morocco
  (Fes) is the CLOUD browser only. Session refusal = new device +
  US datacenter IP for a UK account.
- 2026-11-22 ~18:46 UTC — Mohamed decided: work on the local
  browser Muse built (VM, America — not Fes/Morocco). Cloud browser
  is Fes and cannot be moved. Next step: fresh cookie export after
  he uses the account in his own browser, then re-run
  verify_session.py in the local browser.
- 2026-11-22 ~18:58 UTC — LOGGED IN on retest: Mohamed asked to
  retry the same 27 cookies while watching Gmail. First re-run
  failed on a setup snag (Playwright looked in ~/.cache/ms-playwright
  for chromium-1255; fixed with PLAYWRIGHT_BROWSERS_PATH=
  ~/workspace/.playwright-browsers). Second run: HOME logged-in nav,
  PROFILE 'Edit profile' (owner), STUDIO loads with account identity
  + metrics (all 0, 'Est. rewards', 'No posts yet'), UPLOAD loads.
  No challenge, no code requested; Gmail has no new TikTok mail
  (only 17:01 + 17:41 UTC). Why attempt 2 worked after attempt 1
  was refused is NOT established. Evidence: tiktok-session/
  verification.json + screenshots.
- 2026-11-22 ~19:01 UTC — Mohamed sent a TikTok code he found in
  his Gmail. Not needed: the session is already logged in and no
  step requested a code; the factory Gmail has no new TikTok mail
  (only 17:01 + 17:41 UTC). Code value NOT recorded anywhere.
- 2026-11-22 ~19:02 UTC — Mohamed's instruction: do not ask him for
  verification codes; Muse takes them from Gmail itself when needed
  (TikTok codes reach the factory Gmail, proven 17:01 + 17:41 UTC).
- 2026-11-22 ~19:02 UTC — Mohamed: act without referring back to
  him (codes/session/operation steps); escalate only for standing
  boundaries. Diagnosis subagent spawned for @TheQuizTeaser
  (read-only: profile + Studio + Monetization read).
- 2026-11-22 ~19:06 UTC — Diagnosis DONE (subagent, read-only):
  accounts/thequizteaser/DIAGNOSIS.md, 279 lines. Region United
  Kingdom (Settings verbatim). Picture SET. 0/0/0/0. Account type
  UNKNOWN from web. Monetization: Creator Rewards Ineligible, all
  programmes Ineligible except Gaming Incentive (Recommended),
  total $0.00, 'Get notified when I'm eligible' present. One unread
  Activity notification, unopened. Session still logged in.
  Evidence: tiktok-session/diagnosis-*.json/png. (Subagent report
  said runs to 19:20 UTC; actual file times are 19:03-19:06 UTC.)
- 2026-11-22 ~19:13 UTC — Mohamed asked: is account warm-up
  scientific? Answer (web-checked): No, not in the strict sense —
  TikTok publishes nothing about it for or against; no controlled
  study; day counts (3/7/14) disagree between writers. Defensible
  core only: a new account posting at once with no normal activity
  looks automated; natural browsing/engagement reduces suspicion;
  closest controlled test is one creator's 20-vs-20, not science.
  Decision: no 7-14 day wait; profile is complete, 1 video/day at
  human pace is itself the natural behaviour.
- 2026-11-22 ~19:16 UTC — Mohamed: no 1/day cap; wants heavy
  publishing, and does not want TikTok to see the account as a
  robot; evidence: news accounts publish heavily, nobody banned.
  Cadence revised in EXPERIMENTS.md §8: ramp Day 1 = 1 (capability
  test), Day 2+ = 3/day spaced hours apart, 5+/day after one clean
  week if data supports it. Guards: spacing, per-video variety,
  complete profile, real session, human pace. EXP-001 publish
  started via local-browser Studio upload.
- 2026-11-22 ~19:19 UTC — Mohamed confirmed: do not wait for his
  direction; everything was already agreed; ask only when there is
  a genuine ambiguity. EXP-001 publish subagent running.
- 2026-11-22 ~19:23 UTC — Major ownership correction from Mohamed:
  Muse is the operational and intellectual owner of the project;
  Mohamed sets goal/constraints/permissions only. No unknowns
  turned into questions for him; research, test, decide
  professionally; present results/evidence/decisions. Ask only for
  owner-only actions or financial/legal commitments or fundamental
  ownership/goal changes — and continue all other work meanwhile.
  Voice + GitHub questions withdrawn on the spot: voice stays
  af_heart (audience data judges it later); GitHub suspension
  parked (factory unaffected).
- 2026-11-22 ~19:26 UTC — GitHub check (Mohamed reminded: the
  connector account exists). Status: connected, authenticated;
  pushes succeed all day; Gmail search 'github suspended': no
  messages. The connected account (Musemetafa) is NOT suspended;
  the suspended account he mentioned is a different one whose name
  is unknown. Decision (mine): park it — it does not block the
  factory.
- 2026-11-22 ~19:39 UTC — EXP-001 PUBLISHED 19:35:01 UTC (video
  7711080785582787862, caption exact, Public, 1 view/1 like at
  first check) — WITH DEFECT: AI-generated label OFF. Cause: the
  publish script's background-colour check false-positive (both
  switches transparent); screenshot 05 proves toggle grey. Label
  cannot be added post-publish (no toggle in edit view). Main-agent
  verified the defect from the evidence + screenshot. Decision
  (mine, per 19:23 ownership rule): delete + re-publish correctly
  with real toggle-state verification; fix subagent spawned.
  EXP-002 on hold until the fix is proven.
- 2026-11-22 ~19:50 UTC — EXP-001 FIXED: old video deleted 19:43
  UTC (3-way confirmed); re-published 19:50:09 UTC, new video
  7711084680379895063, AI label ON verified 3 ways (DOM chromatic
  rgb(32,213,236), blue-toggle screenshot, public page 'Creator
  labelled as AI-generated'). Two safe failures on the way (JS
  .rstrip TypeError; confirm modal). Measurement window from
  19:50 UTC, judged 2026-11-29. EXP-002 may proceed; Day 2 = 3/day.
- 2026-11-22 ~19:55 UTC — Module 3 DONE (19:45 loop run):
  research/curiosity-science-2026-11-22.md, 838 lines. D11 NONE →
  LEARNING; queue row 3 marked done; M2 rule 6 CONFIRMED [ACADEMIC]
  + refined in DESIGN_RULES.md. Next: M4 gamification (D12).
- 2026-11-22 ~19:55 UTC — Mohamed's self-discovery charter
  received and recorded (MEMORY.md): Muse builds its own strength,
  discovers the unknown, Gmail registration authority for free
  services (unique credentials, no unified password, no payment/
  card/auto-converting subs without authorization), no collecting
  accounts/tools for count, actions not promises.
- 2026-11-22 ~19:56 UTC — Day-2 production started (subagent):
  trivia round 2 + riddle round 2 in prototype-2/, M3 §9 rules
  applied (foothold/guess tests, rising difficulty, common-mistake
  slot, reveal + one-line why + clean beat). No publishing tonight.
- 2026-11-22 ~20:00 UTC — 19:45 loop run closed M3: fold-in complete
  (DESIGN_RULES.md Rule 4 question design; LEARNING.md "Rules adopted
  from Module 3"; EXPERIMENT_LOG.md H-M3-1..4 queued); STATE.md Next
  step rewritten (M4 next; EXP-002 + round-2 on the 3/day ramp from
  2026-11-23; EXP-001 judged 2026-11-29); commercial-discipline
  status corrected (account exists, Creator Rewards Ineligible);
  19:55 self-discovery charter recorded in Decisions. Push to GitHub
  attempted in this run; outcome in the sync record / next run.
- 2026-11-22 ~20:16 UTC — Day-2 production DONE: prototype-2/
  trivia-round-2.mp4 (105.97 s, SHA 1c75f2b8…) + riddle-round-2.mp4
  (109.49 s, SHA ad9b3fcc…), both PASS (safe-zone 0 failed,
  black/freeze/silence 0, byte-identical reruns, WER 0.019/0.017).
  M3 applied (1.5 s clean holds, foothold/guess, common-mistake
  Antarctic desert). Real defect: Q4 6-line caption overlapped the
  answer text — checker cannot catch text-on-text overlap; new
  Rule 3 (reveal captions ≤4 lines). Day 2's 3 videos READY:
  EXP-002 riddle v2 + trivia r2 + riddle r2. Nothing published.
- 2026-11-22 ~23:01 UTC — Push outcome: FAILED (pending approval).
  Two snapshot-push attempts (10 files, message "Module 3 curiosity
  science + EXP-001 fixed and live; M3 rules adopted"); each raised a
  GitHub write-approval request that timed out ungranted (20:04:15 UTC
  and 21:01:31 UTC). Remote head verified still 05787cb4 after both.
  No retry in this run per the loop rules. Blocker recorded in
  STATE.md; the push must be retried next run with Mohamed's approval.
- 2026-11-23 ~00:05 UTC — Push LANDED on Mohamed's approval in the
  main chat (commit 576f0c55, 10 files, message "Module 3 curiosity
  science + EXP-001 fixed and live; M3 rules adopted"). The manifest
  file had been cleaned up, so it was recreated from the 20:04
  command before pushing. Remote head verified 576f0c55. Blocker
  resolved; sync record updated (16 entries).
- 2026-11-23 ~00:08 UTC — Second push LANDED (commit f29b05a9, 3
  files: STATE.md, RUNLOG.md, prototype-2/REPORT.md). Approval
  history shows both tonight's approvals were "Allowed" (once),
  not a lasting allow — that is why every push asks again. No
  standing exec grant exists in permissions (verified list_active,
  both pages). Fix in progress: next push card, Mohamed to look
  for the lasting always-allow choice; fallback if the card does
  not offer it is to batch pushes to once a day (needs his yes,
  it changes the loop job).
- 2026-11-23 ~00:11 UTC — Third push LANDED (commit 8fa1863f, 2
  files: STATE.md, RUNLOG.md). Lasting-option test: decision
  recorded "Allowed" again (00:11:05 UTC) — the push card appears
  to offer only a one-time allow; no standing grant exists.
  Proposed fix (awaits Mohamed's yes): remove auto-push from the
  loop entirely; pushes only from the main chat while he is present.
- 2026-11-23 ~00:13 UTC — Mohamed approved (despite doubt) removing
  auto-push from the loop. Cron job video-factory-loop updated
  (step 5: no pushes from runs; record pending files in STATE.md),
  OPERATIONS.md updated to match. Next run 01:45 UTC will work
  without a push card. Pending push: OPERATIONS.md, STATE.md,
  RUNLOG.md (last pushed 8fa1863f). Reversible on his word.

- 2026-11-23 ~02:05 UTC — Loop run (video-factory-loop, scheduled
  01:45). Module 4 DONE: research/gamification-habits-2026-11-23.md
  (1,384 lines, D12 NONE → LEARNING, 12 rules in LEARNING.md,
  EXP-R1–R7 queued). Two Scan 1 citations corrected: Duolingo churn
  47% → 28% does not verify (withdrawn); no "2016 Frontiers streak
  study" exists (real paper Huynh & Iida 2017). EXP-002 publish
  FAILED ~01:55 UTC: Post click silently did not complete (form
  still open after 180 s, no error); account verified unchanged
  (only EXP-001, 2 views / 1 like). Second script defect found: it
  first recorded PUBLISHED with EXP-001's ID from a stale profile
  link — evidence corrected to FAILED. Script fixed in this run
  (publish_exp002.py: Post-still-open = explicit FAIL; profile
  verification must match the SAME video ID). Retry in a later run
  with the fixed script. No push (loop rule; pending files listed
  in STATE.md). Next: M5 US audience study + EXP-002 retry.

- 2026-11-23 ~08:05 UTC — Loop run (video-factory-loop, scheduled
  07:45). Two parallel workstreams, both DONE. (1) Module 5 DONE:
  research/us-audience-2026-11-23.md (1,055 lines, D4 NONE →
  LEARNING, 11 rules in LEARNING.md). Deciding question answered:
  the audience is NOT largely minors — teens ~9–13% of US TikTok
  users (~15.0M of ~114.5M; TikTok's own letter: average US user age
  over 30). M4 minor constraints stand, re-grounded; EXP-R1–R7 all
  survive (R5 climax day redesigned to Tue/Wed); 2 non-American
  markers found in our own scripts (metric units, "rub it out").
  (2) EXP-002 PUBLISHED on retry ~07:52 UTC — video
  7711271722791521558, AI label ON verified live on the public page,
  Studio Content confirms 2 videos. Third script defect found: the
  click succeeded but TikTok redirected to /tiktokstudio/content, so
  the script misrecorded FAILED; evidence corrected by hand. Script
  fix required BEFORE any further publish (Studio-Content verdict,
  draft-banner handling, console/network capture). No push (loop
  rule; pending files listed in STATE.md). Next: fix publish script,
  M6 TikTok SEO (D2), then publish trivia r2 + riddle r2 spaced on
  the 3/day ramp; EXP-001 judged 2026-11-29, EXP-002 judged
  2026-11-30.

- 2026-11-23 ~10:40 UTC — Publish-script fix DONE (research run, ahead
  of the 13:45 loop): `tiktok-session/publish_exp002.py` — third script
  defect closed. Post-click verdict now via Studio Content (new-ID +
  exact-caption match), leftover-draft banner/modal discarded before
  upload, console/pageerror/failed-request capture at Post-click time,
  public-page AI-label re-check, profile grid dropped as a verifier.
  Compiles (py_compile); matching logic tested against the recorded
  07:56 UTC Studio Content evidence (check-status.json): exact caption
  matches, a future new ID is detected, a wrong caption is rejected,
  and EXP-002's ID is now a known prior. NOT run live (that would
  attempt a publish) — first live proof is the next publish run.
  STATE.md Next step 1 updated. No push (loop rule; pending files
  unchanged, still 8).

- 2026-11-23 ~15:15 UTC — Loop run (video-factory-loop, scheduled
  13:45). Two parallel workstreams, both DONE. (1) Module 6 DONE:
  research/tiktok-seo-2026-11-23.md (2,187 lines, D2 NONE → LEARNING,
  8 rules in LEARNING.md, keyword routine from the next build,
  H-SEO-1–H-SEO-4 queued). Search ranks on match quality not
  popularity [OFFICIAL]; three layers have TikTok's own words
  (Academy via Captson) with no published weights; small accounts rank
  (SocialSeal 18,140 searches — brand/travel sample, a prior not proof
  about quiz); hashtags capped at five; Manage Keywords (Apr 2026)
  exists, effect UNPROVEN; search value is one of four paid Rewards
  metrics, weight unpublished, no RPM; invented 1.2×–1.5× multiplier
  named and rejected. Honest gaps: no US quiz/trivia search behaviour
  in any source (seed queue 10/12 UNEVIDENCED); Google Trends 429
  (hard stop, no data); Academy text second-hand. (2) EXP-003
  PUBLISHED ~13:49 UTC — trivia round 2, video 7711363744470748438,
  caption exact, Public, AI label ON verified three ways; clean
  first-attempt publish, no script defect; independent verification
  13:50:56 UTC (Studio Content + public page). Account now holds
  THREE videos. Launch note: venv-playwright python +
  PLAYWRIGHT_BROWSERS_PATH. No push (loop rule; pending files listed
  in STATE.md; last pushed 8fa1863f verified against the sync record).
  Next: publish riddle r2 spaced on the 3/day ramp; M7 performance
  analysis; EXP-001 judged 2026-11-29, EXP-002/EXP-003 judged
  2026-11-30.

- 2026-11-23 ~16:30 UTC — Research run ahead of the 19:45 loop: EXP-004
  publish script prepared, NOT run. `tiktok-session/publish_exp004.py`
  copied from publish_exp003.py (VIDEO riddle-round-2.mp4, SHA ad9b3fcc…
  verified against the 20:16 UTC production record; OUT publish-exp004;
  caption "3 riddles. All everyday objects. How many did you solve? 🧠
  #Riddle #Riddles #BrainTeaser #Puzzle #QuizTime" — new and distinct from
  EXP-002's caption, same 5 hashtags, M6 cap; EXP-003 ID added to
  KNOWN_VIDEO_IDS). py_compile OK; diff vs publish_exp003.py is only the
  intended fields. STATE.md Next step 1 updated with the note. No publish
  attempted (spacing: EXP-003 went live 13:49 UTC; riddle r2 is the
  19:45 run's job). No push (loop rule; pending files unchanged, still 9).

- 2026-11-23 ~19:47 UTC — Loop run (19:45): EXP-004 PUBLISHED — riddle round 2, video 7711455823385464086 (https://www.tiktok.com/@thequizteaser/video/7711455823385464086), caption exact, Public, AI label ON verified three ways (chromatic rgb(32,213,236) + blue-toggle screenshot; public page "Creator labelled as AI-generated"). Independent verification 19:48:02 UTC (fresh browser, check_exp004_status.py): Studio Content lists all four videos, row text exact caption; public page caption + AI label, "1m ago", 0/0/0. First launch failed on a runbook miss (headed browser without X server — must use xvfb-run -a), not a script defect; retry under xvfb-run was a clean first-attempt publish, no challenge, no leftover draft. Day-2 3/day ramp COMPLETE (EXP-002 07:52, EXP-003 13:49, EXP-004 19:47 UTC, ~6 h spacing); account holds FOUR videos. Measurement window judged 2026-11-30 (needs ≥1,000 views). Evidence: tiktok-session/publish-exp004/ (run.log, publish-evidence.json, check-status.json, screenshots, 06-post-console.json); EXPERIMENT_LOG.md EXP-004 entry written. No push (loop rule; pending files unchanged — STATE.md, RUNLOG.md, EXPERIMENT_LOG.md, OPERATIONS.md, M4/M5/M6 reports, LEARNING.md, Scan 1 correction; last pushed 8fa1863f verified against the sync record). Next: produce Day-3 round-3 videos (trivia r3 + riddle r3 + third) with the M6 keyword routine, publish as EXP-005/006/007 spaced hours apart; EXP-001 judged 2026-11-29, EXP-002/003/004 judged 2026-11-30; M7 performance analysis after the windows close.

- 2026-11-24 ~02:53 UTC — Loop run (01:45): Day-3 round-3 production + EXP-005 publish, with a defect found after publish, fixed, and re-published. (1) Production (two subagents): prototype-3/ — trivia r3 (97.23 s, SHA b1b598d2… after fix), riddle r3 (97.14 s, SHA 825aeb29…), school trivia (95.08 s, SHA ce64ddfc… after fix); all PASS (safe-zone 0 failed, black/freeze/silence 0, byte-identical reruns, WER 0.022/0.025/0.055; topic phrases survive Whisper in the intros for EXP-005/006 verbatim, EXP-007 heard "school subject's quiz"). Scripts came from the 2026-11-23 ~20:30 UTC research run (fact-checked, M3, M6 routine; phrases UNEVIDENCED in CSI). Defects fixed in production: title auto-fit (KNOWLEDGE 462 px > 440 px column, 293/2917 frames failed); "maths"→"math" (British marker, EXP-007 rebuilt). (2) EXP-005 v1 PUBLISHED 02:10:42 UTC (video 7711554486526922006, clean first attempt, AI label ON, independent verification 02:12:59 UTC). (3) Defect found AFTER publish by viewing full-res intro/outro frames: 3-line subtitles struck through the titles (EXP-005 intro/outro, EXP-007 intro) — the checker only tests containment. Pipeline fix: render.py bottom-anchors subtitles above the title (min(310, 430 − n×lh − 16), font shrinks past 3 lines); layout.py check_boxes now fails frames on subtitle∩caption∩title / caption∩answer overlap; DESIGN_RULES.md Rule 1 records the rule + requires full-res intro AND outro frames in every verification. EXP-005/007 re-rendered and re-verified PASS (intro/outro frames viewed clean by two runs); EXP-006 regression re-render byte-identical (SHA unchanged). (4) EXP-005 v1 (0 views) DELETED 02:45 UTC and RE-PUBLISHED as v2 02:52:28 UTC (video 7711565303892692227, same caption, AI label ON three ways, independent verification 02:53:10 UTC: Studio Content exactly 5 videos, public page caption + AI label). Deletion confirmed three ways (URL dead, profile links, Studio Content list); the delete script's "row gone = False" is a script defect (hardcoded EXP-001 caption check — recorded in STATE.md, fix before any future delete). A one-off deletion check script failed twice on a Studio Content load timeout via a fresh browser context (the publish/delete scripts use the persistent profile) and was removed. Minor cosmetic issue recorded, not a blocker: outro arrow icon kisses the "C" of "Comment" by a few px. Publish scripts ready: publish_exp006.py (riddle r3) for the 07:45 run, publish_exp007.py (school trivia, "math" caption) for the 13:45 run — both carry EXP-005's v2 ID; EXP-007's script still needs EXP-006's ID (TODO in script). Check scripts must be copied with the new video ID AND the correct CAPTION (this run's first check searched for EXP-004's caption). Measurement windows: EXP-005/006/007 judged 2026-12-01; EXP-001 2026-11-29; EXP-002/003/004 2026-11-30. No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f).

- 2026-11-24 ~07:50 UTC — Loop run (07:45): EXP-006 PUBLISHED — riddle round 3, video 7711641515281370390 (https://www.tiktok.com/@thequizteaser/video/7711641515281370390), caption exact, Public, AI label ON verified three ways (chromatic rgb(32,213,236) + blue-toggle screenshot pre-Post; public page "Creator labelled as AI-generated"). Clean first-attempt publish, no challenge, no leftover draft, no script defect. Independent verification 07:49:04 UTC (fresh browser, check_exp006_status.py): Studio Content lists all six videos (new first, "24 Nov, 7:47 am", Public, 0/0/0) + public page caption + AI label ("1m ago", 0/0/0). Account now holds SIX videos. Day-3 ramp so far: EXP-005 02:52, EXP-006 07:47 UTC (~5 h spacing). Measurement window judged 2026-12-01 (needs ≥1,000 views). Evidence: tiktok-session/publish-exp006/ (run.log, publish-evidence.json, check-status.json, check.log, screenshots, 06-post-console.json); EXPERIMENT_LOG.md EXP-006 entry written. Runbook note: the check-script copy needed TWO fixes this time — CAPTION and the OUT dir (it still pointed at publish-exp005); update ID + CAPTION + OUT when copying a check script. publish_exp007.py now carries EXP-006's ID in KNOWN_VIDEO_IDS (TODO cleared this run). Counts of the other videos at the 07:49 check (own verification traffic, not audience signal): EXP-001 2/1, EXP-002 1/1, EXP-003 1/1, EXP-004 2/1, EXP-005 1/0. No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f verified against the sync record). Next: publish EXP-007 (school trivia) at the 13:45 run; EXP-001 judged 2026-11-29, EXP-002/003/004 judged 2026-11-30, EXP-005/006/007 judged 2026-12-01; M7 performance analysis after the windows close.

- 2026-11-24 ~13:50 UTC — Loop run (13:45): EXP-007 PUBLISHED — school-subjects trivia, video 7711734381240651031 (https://www.tiktok.com/@thequizteaser/video/7711734381240651031), caption exact ("math", not "maths"), Public, AI label ON verified three ways (chromatic rgb(32,213,236) + blue-toggle screenshot pre-Post; public page "Creator labelled as AI-generated"). Clean first-attempt publish, no challenge, no leftover draft, no script defect. Independent verification 13:49:20 UTC (fresh browser, check_exp007_status.py): Studio Content lists all seven videos (new first, "24 Nov, 1:48 pm", Public, 0/0/0) + public page caption + AI label ("1m ago", 00:09/01:35, 0/0/0). Day-3's 3-video ramp is now COMPLETE (EXP-005 02:52, EXP-006 07:47, EXP-007 13:48 UTC, ~5–6 h spacing); account holds SEVEN videos. Measurement window judged 2026-12-01 (needs ≥1,000 views). Evidence: tiktok-session/publish-exp007/ (run.log, publish-evidence.json, check-status.json, check.log, screenshots, 06-post-console.json); EXPERIMENT_LOG.md EXP-007 entry written. Runbook note: the first launch was killed and relaunched because `tee` failed ("No such file or directory") — publish-exp007/ did not exist yet when tee started; mkdir the OUT dir before launching a publish/check script with tee. Check script copy needed all three fixes again (ID + CAPTION + OUT dir), all verified before running. Counts of the other videos at the 13:49 check (own verification traffic, not audience signal): EXP-001 2/1, EXP-002 1/1, EXP-003 1/1, EXP-004 2/1, EXP-005 1/0, EXP-006 0/0. No push (loop rule; pending files unchanged — STATE.md, RUNLOG.md, EXPERIMENT_LOG.md, OPERATIONS.md, M4/M5/M6 reports, LEARNING.md, Scan 1 correction, prototype-3/ files; last pushed 8fa1863f verified against the sync record). Next: produce Day-4 round-4 videos (3 new) at the 19:45 run, publish EXP-008 at the 01:45 run; EXP-001 judged 2026-11-29, EXP-002/003/004 judged 2026-11-30, EXP-005/006/007 judged 2026-12-01; M7 performance analysis after the windows close.

- 2026-11-24 ~20:45 UTC — Loop run (19:45): Day-4 round-4 production DONE (coordinator + 6 subagents). `prototype-4/` — EXP-008 did-you-know facts true/false (94.68 s, SHA e79564f1…), EXP-009 riddle round 4 hard riddles (95.43 s, SHA cdc68aa9…), EXP-010 geography trivia (90.83 s, SHA e56b4446…); all PASS (safe-zone 0 failed incl. overlap rule, black/freeze/silence 0, byte-identical reruns, WER 0.000/0.021/0.052; intro AND outro full-res frames viewed clean). Slate: one clean single-variable test per video vs round-3 controls — second-wave facts debut (HOOKS.md #3) vs EXP-005; Stakes hook + harder riddles vs EXP-006; geography axis + HOOKS.md #1 adapted (no unmeasured pass-rate claim, M5 rule 7) vs EXP-005. All items fact-checked with sources + honest caveats in prototype-4/REPORT.md. 4 pipeline defects found and fixed at root cause in prototype-4/render.py: outro arrow kissing "Comment" (icons moved to right edge — the round-3 cosmetic issue, now fixed), header-label overflow (2841/2841 frames failed, auto-fit added), caption 1 px left overhang (ink-box centring), caption highlight lag (end-time matching). Superseded SHAs recorded in the report and must NOT be published (facts 03b1db1d…/878acf8e…/d985dc25…, riddle 474976dc…, geography 78d13fd7…). Process lesson: freeze the pipeline before fanning out parallel renders — fixes landed mid-run and regression re-renders caught the drift. CSI phrase check NOT completed (tiktok.com/csi is a login wall via text fetch; no live-browser access this run) — all three topic phrases stay UNEVIDENCED in CSI; first CSI read still needs the logged-in browser session. Publish script ready: tiktok-session/publish_exp008.py (VIDEO facts-round-1.mp4, OUT publish-exp008, EXP-007 ID 7711734381240651031 in KNOWN_VIDEO_IDS; py_compile OK; diff only intended fields) — verified by the loop run (SHAs recomputed, diff checked). NOT run — nothing published. No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f verified against the sync record). Next: publish EXP-008 at the 01:45 run (2026-11-25), EXP-009 at 07:45, EXP-010 at 13:45; EXP-001 judged 2026-11-29, EXP-002/003/004 judged 2026-11-30, EXP-005/006/007 judged 2026-12-01; M7 performance analysis after the windows close.

- 2026-11-25 ~01:50 UTC — Loop run (01:45): EXP-008 PUBLISHED — did-you-know facts true/false round, video 7711919735197240598 (https://www.tiktok.com/@thequizteaser/video/7711919735197240598), caption exact, Public, AI label ON verified three ways (chromatic rgb(32,213,236) + blue-toggle screenshot pre-Post; public page "Creator labelled as AI-generated"). Clean first-attempt publish, no challenge, no leftover draft, no script defect. Independent verification 01:48:53 UTC (fresh browser, check_exp008_status.py): Studio Content lists the new video first ("25 Nov, 1:47 am", Public, 0/0/0) + public page caption + AI label ("1m ago", 0/0/0). Account now holds EIGHT videos. Post-publish traffic check ~01:50 UTC (check_traffic_exp008.py): Analytics last 7 days unchanged — views 6, profile views 13, likes 5, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%; search queries no data. The reach gate is unchanged; EXP-008 is a fresh probe. EXP-001 confirmed still live via its public page (paginated off the Content first page at 7 rows/page — not a deletion). Counts of the other videos at the 01:48 check (own verification traffic, not audience signal): EXP-007 1/1, EXP-006 0/0, EXP-005 1/0, EXP-004 2/1, EXP-003 1/1, EXP-002 1/1. Measurement window judged 2026-12-02 (needs ≥1,000 views). Evidence: tiktok-session/publish-exp008/ (run.log, publish-evidence.json, check-status.json, check.log, screenshots, 06-post-console.json) + traffic-check-exp008/ (traffic-check.json, check2.log, screenshots); EXPERIMENT_LOG.md EXP-008 entry written. Runbook notes: (1) mkdir the OUT dir before launching ANY script with tee — the traffic-check script's first launch failed on the same miss as EXP-007's publish. (2) A failed tee launch leaves an orphaned Chromium holding the tiktok-session/profile lock; the relaunch then fails with "Opening in existing browser session" — kill the orphaned browser before relaunching (relay proxy stays up). publish_exp009.py ready (riddle r4, SHA cdc68aa9… verified, EXP-008 ID in KNOWN_VIDEO_IDS, py_compile OK, diff only intended fields) and publish-exp009/ OUT dir pre-created. No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f verified against the sync record). Next: publish EXP-009 (riddle round 4) at the 07:45 run, EXP-010 (geography trivia) at the 13:45 run; EXP-001 judged 2026-11-29, EXP-002/003/004 judged 2026-11-30, EXP-005/006/007 judged 2026-12-01, EXP-008 judged 2026-12-02; M7 performance analysis after the windows close.

- 2026-11-25 ~07:55 UTC — Loop run (07:45): EXP-009 PUBLISHED — hard riddles round 4, video 7712012495359167766 (https://www.tiktok.com/@thequizteaser/video/7712012495359167766), caption exact, Public, AI label ON verified three ways (chromatic rgb(32,213,236) + blue-toggle screenshot pre-Post; public page "Creator labelled as AI-generated"). The publish script recorded UNVERIFIED — a listing-lag false negative, not a failed publish: its immediate Studio Content read (12 s wait) found only the 8 known IDs, but an independent fresh-browser check at 07:49:12 UTC (check_exp009_status.py) found the new video listed first with the exact caption, and check_exp009_public.py confirmed the public page (caption + AI label); no leftover draft. Evidence corrected by hand (publish-evidence.json: status PUBLISHED, video ID, post URL, published time ~07:47 UTC approximate). Console capture (06-post-console.json, 389 events) shows only TikTok-side noise plus a requestfailed burst at 07:46:37 (navigation abort) and two failed /api/v1/video/upload/auth/ calls — consistent with the navigation, not proof of a failed submit, since the video demonstrably published. Script fix applied to publish_exp010.py before the next publish: verify_in_studio_content retries once after 90 s before declaring UNVERIFIED. Post-publish traffic check ~07:55 UTC (check_traffic_exp009.py): Analytics last 7 days unchanged — views 6, profile views 13, likes 5, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%; search queries no data. The reach gate is unchanged; EXP-009 is a fresh probe. EXP-001 confirmed still live via its public page. Account now holds NINE videos. Day-4's 3-video ramp so far: EXP-008 01:47, EXP-009 ~07:47 UTC (~6 h spacing). Measurement window judged 2026-12-02 (needs ≥1,000 views). Evidence: tiktok-session/publish-exp009/ (run.log, publish-evidence.json corrected, check-status.json, check.log, check-public.json, check-public.log, screenshots, 06-post-console.json) + traffic-check-exp009/ (traffic-check.json, check.log, screenshots); EXPERIMENT_LOG.md EXP-009 entry written. publish_exp010.py ready (geography, SHA e56b4446… verified, EXP-009 ID in KNOWN_VIDEO_IDS, listing-lag retry added, py_compile OK, diff only intended fields) and publish-exp010/ OUT dir pre-created. No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f verified against the sync record). Next: publish EXP-010 (geography trivia) at the 13:45 run; produce Day-5 round-5 videos at the 19:45 run (nothing exists yet for Day 5); EXP-001 judged 2026-11-29, EXP-002/003/004 judged 2026-11-30, EXP-005/006/007 judged 2026-12-01, EXP-008/009 judged 2026-12-02; M7 performance analysis after the windows close.

- 2026-11-25 ~13:52 UTC — Loop run (13:45): EXP-010 PUBLISHED — geography trivia round 4, video 7712105224067976470 (https://www.tiktok.com/@thequizteaser/video/7712105224067976470), caption exact, Public, AI label ON verified three ways (chromatic rgb(32,213,236) + blue-toggle screenshot pre-Post; public page "Creator labelled as AI-generated"). Clean first-attempt publish, no challenge, no leftover draft, no script defect. Studio Content listed the new ID + exact caption on the FIRST attempt — the 90 s listing-lag retry added after EXP-009 was not needed; the listing was live within ~12 s. Independent verification 13:48:16 UTC (fresh browser, check_exp010_status.py): Studio Content lists the new video first with the exact caption, no leftover draft; public-page check 13:48:50 UTC (check_exp010_public.py): caption + AI label ("1m ago", 00:16/01:30, 0/0/0). Account now holds TEN videos. Day-4's 3-video ramp is now COMPLETE (EXP-008 01:47, EXP-009 ~07:47, EXP-010 13:47 UTC, ~6 h spacing). Post-publish traffic check ~13:49 UTC (check_traffic_exp010.py): Analytics last 7 days unchanged — views 6, profile views 13, likes 5, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%; search queries no data. The reach gate is unchanged; EXP-010 is a fresh probe. EXP-001 confirmed still live via its public page. Measurement window judged 2026-12-02 (needs ≥1,000 views). Evidence: tiktok-session/publish-exp010/ (run.log, publish-evidence.json, check-status.json, check.log, check-public.json, check-public.log, screenshots, 06-post-console.json) + traffic-check-exp010/ (traffic-check.json, check.log, screenshots); EXPERIMENT_LOG.md EXP-010 entry written. No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f verified against the sync record). Next: produce Day-5 round-5 videos (3 NEW) at the 19:45 run; EXP-011 publishes at the 01:45 run (2026-11-26); EXP-001 judged 2026-11-29, EXP-002/003/004 judged 2026-11-30, EXP-005/006/007 judged 2026-12-01, EXP-008/009/010 judged 2026-12-02; M7 performance analysis after the windows close.

- 2026-11-25 ~20:40 UTC — Loop run (19:45): Day-5 round-5 production DONE (coordinator + 7 subagents, pipeline frozen before fan-out, freeze held). `prototype-5/` — EXP-011 trivia round 5 (93.53 s, SHA 17eaa43f…), EXP-012 riddle round 5 (102.52 s, SHA 4d302ba5…), EXP-013 facts round 2 (92.61 s, SHA c7f3580b…); all PASS as regression builds (safe-zone 0 failed incl. overlap rule, black/freeze/silence 0, byte-identical reruns, WER 0.018/0.157/0.012; intro, literal frame 0, frame-0 tile, outro, reveal/hold/think frames viewed clean). Slate: one clean single-variable test per video — trivia HOOKS #3 Teased Answer vs EXP-005; riddle HOOKS #5 Common Mistake vs EXP-006; facts HOOKS #1 Direct Question (adapted) vs EXP-008. Third-format decision: facts round 2, NOT the science/history explainer — one video cannot judge a format (EXP-008 unjudged until 2026-12-02); the explainer needs a new beat structure and stays queued for round 6. All 13 items fact-checked with sources (REPORT.md + FACTCHECK.md); 0 repeats vs rounds 1–4; British-marker grep 0; no pass-rate claims; topic phrases UNEVIDENCED in CSI. **Defects fixed at root cause in prototype-5/render.py:** (1) trivia Q4 safe-zone fail (211/2806 frames, 7-line question 10 px below the safe box) — ask-branch leading auto-fit. (2) **Frame-0 cover blank — PRE-EXISTING, all 10 published videos:** intro title popped/faded in, invisible at literal t=0 (bright fraction 0.000) — the default cover of every published video so far is a blank frame. Fix: intro title at full scale/opacity from t=0; verified on all three (facts bright fraction 0.1244; tile checks PASS). Back-catalogue keeps the old cover; no re-publish proposed. (3) Near-miss: an edit dropped `elif kind == "outro":` (file still compiled); caught by reading the region back, repaired; final diff vs round-4 shows exactly the two intended changes. (4) "Monarchy" caption worry was wrong — captions are drawn from script text. **Accepted:** riddle WER 0.157 is a deterministic Whisper dropout on two spans (audio proven correct; caption re-run reproduced 0.157 exactly); on-screen text correct. **Superseded SHAs, must NOT be published:** trivia 0441e300…, facts aea2994c…, riddle d5b49694…. Runtime restart killed the facts/riddle run-B renders mid-flight; both re-rendered cleanly. Publish script ready: tiktok-session/publish_exp011.py (VIDEO trivia-quiz-round-5.mp4, OUT publish-exp011, EXP-010 ID 7712105224067976470 in KNOWN_VIDEO_IDS; py_compile OK; diff only intended fields) — verified independently by this run (SHAs recomputed, durations checked, OUT dir pre-created). Minor note: publish_exp010.py's docstring still says "EXP-007" (copy artefact in the source file) — fix on the next script copy. Nothing published; no push (loop rule; pending files listed in STATE.md incl. the new prototype-5/ files; last pushed 8fa1863f verified against the sync record). Next: publish EXP-011 at the 01:45 run (2026-11-26), EXP-012 at 07:45, EXP-013 at 13:45; EXP-001 judged 2026-11-29, EXP-002/003/004 judged 2026-11-30, EXP-005/006/007 judged 2026-12-01, EXP-008/009/010 judged 2026-12-02; M7 performance analysis after the windows close.

- 2026-11-26 ~01:55 UTC — Loop run (01:45): EXP-011 PUBLISHED — trivia round 5, video 7712290822451891478 (https://www.tiktok.com/@thequizteaser/video/7712290822451891478), caption exact, Public, AI label ON verified three ways (chromatic rgb(32,213,236) + blue-toggle screenshot pre-Post; public page "Creator labelled as AI-generated"). Clean first-attempt publish, no challenge, no leftover draft, no script defect. Studio Content listed the new ID + exact caption on the FIRST attempt — the 90 s listing-lag retry added after EXP-009 was not needed; the listing was live within ~12 s. Independent verification (fresh browser, check_exp011_status.py): Studio Content lists the new video first with the exact caption, no leftover draft; public-page check (check_exp011_public.py): caption + AI label. Account now holds ELEVEN videos. First published video with the frame-0 cover fix (intro title at full scale/opacity from t=0) — the first 10 videos' default covers are blank frames. Post-publish traffic check ~01:52 UTC (check_traffic_exp011.py): Analytics last 7 days — video views 8 (was 6), profile views 18 (was 13), likes 6 (was 5), comments 0, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%; search queries no data — the +2 views / +5 profile views / +1 like are own verification traffic, not audience signal; the reach gate is unchanged; EXP-011 is a fresh probe. EXP-001 confirmed still live via its public page. Per-video top posts (7-day window): EXP-004 2, EXP-001 2, EXP-007 1, EXP-005 1, EXP-003 1; EXP-011 at 0, minutes old. Measurement window judged 2026-12-03 (needs ≥1,000 views). Evidence: tiktok-session/publish-exp011/ (run.log, publish-evidence.json, check-status.json, check.log, check-public.json, check-public.log, screenshots, 06-post-console.json) + traffic-check-exp011/ (traffic-check.json, check.log, screenshots); EXPERIMENT_LOG.md EXP-011 entry written. publish_exp012.py ready (riddle r5, SHA 4d302ba5… verified, EXP-011 ID in KNOWN_VIDEO_IDS, py_compile OK, diff only intended fields) and publish-exp012/ OUT dir pre-created. No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f verified against the sync record). Next: publish EXP-012 (riddle round 5) at the 07:45 run, EXP-013 (facts round 2) at 13:45; EXP-001 judged 2026-11-29, EXP-002/003/004 judged 2026-11-30, EXP-005/006/007 judged 2026-12-01, EXP-008/009/010 judged 2026-12-02, EXP-011 judged 2026-12-03; M7 performance analysis after the windows close.

- 2026-11-26 ~07:52 UTC — Loop run (07:45): EXP-012 PUBLISHED — riddle round 5, video 7712383523113438486 (https://www.tiktok.com/@thequizteaser/video/7712383523113438486), caption exact, Public, AI label ON verified three ways (chromatic rgb(32,213,236) + blue-toggle screenshot pre-Post; public page "Creator labelled as AI-generated"). Clean first-attempt publish, no challenge, no leftover draft, no script defect. Studio Content listed the new ID + exact caption on the FIRST attempt — the 90 s listing-lag retry added after EXP-009 was not needed; the listing was live within ~12 s. Independent verification (fresh browser, check_exp012_status.py): Studio Content lists the new video first with the exact caption, no leftover draft; public-page check (check_exp012_public.py): caption + AI label. Account now holds TWELVE videos. Second published video with the frame-0 cover fix. Post-publish traffic check ~07:52 UTC (check_traffic_exp012.py): Analytics last 7 days UNCHANGED from the EXP-011 check — views 8, profile views 18, likes 6, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%; search queries no data — the reach gate is unchanged; EXP-012 is a fresh probe. EXP-001 confirmed still live via its public page. Per-video top posts (7-day window): EXP-004 2, EXP-001 2, EXP-007 1, EXP-005 1, EXP-003 1; EXP-012 at 0, minutes old. Console capture (286 events) shows only TikTok-side page noise. Measurement window judged 2026-12-03 (needs ≥1,000 views). Evidence: tiktok-session/publish-exp012/ (run.log, publish-evidence.json, check-status.json, check.log, check-public.json, check-public.log, screenshots, 06-post-console.json) + traffic-check-exp012/ (traffic-check.json, check.log, screenshots); EXPERIMENT_LOG.md EXP-012 entry written. publish_exp013.py ready (facts round 2, SHA c7f3580b… verified, EXP-012 ID in KNOWN_VIDEO_IDS, py_compile OK, diff only intended fields) and publish-exp013/ OUT dir pre-created. No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f verified against the sync record). Next: publish EXP-013 (facts round 2) at the 13:45 run; produce Day-6 round-6 videos at the 19:45 run so EXP-014 can publish at the 01:45 run (2026-11-27); EXP-001 judged 2026-11-29, EXP-002/003/004 judged 2026-11-30, EXP-005/006/007 judged 2026-12-01, EXP-008/009/010 judged 2026-12-02, EXP-011/012 judged 2026-12-03; M7 performance analysis after the windows close.

- 2026-11-26 ~13:52 UTC — Loop run (13:45): EXP-013 PUBLISHED — facts round 2, video 7712476335930674454 (https://www.tiktok.com/@thequizteaser/video/7712476335930674454), caption exact, Public, AI label ON verified three ways (chromatic rgb(32,213,236) + blue-toggle screenshot pre-Post; public page "Creator labelled as AI-generated"). Clean first-attempt publish, no challenge, no leftover draft, no script defect. Studio Content listed the new ID + exact caption on the FIRST attempt — the 90 s listing-lag retry added after EXP-009 was not needed; the listing was live within ~12 s. Independent verification (fresh browser, check_exp013_status.py): Studio Content lists the new video first with the exact caption, no leftover draft; public-page check (check_exp013_public.py): caption + AI label. Account now holds THIRTEEN videos. Third published video with the frame-0 cover fix. Day-5's 3-video ramp is now COMPLETE (EXP-011 01:47, EXP-012 07:47, EXP-013 13:47 UTC, ~6 h spacing). Post-publish traffic check ~13:50 UTC (check_traffic_exp013.py): Analytics last 7 days UNCHANGED from the EXP-012 check — views 8, profile views 18, likes 6, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%; search queries no data — the reach gate is unchanged; EXP-013 is a fresh probe. EXP-001 confirmed still live via its public page. Per-video top posts (7-day window): EXP-004 2, EXP-001 2, EXP-007 1, EXP-005 1, EXP-003 1; EXP-013 at 0, minutes old. Console capture (347 events) shows only TikTok-side page noise (same class as prior publishes). Measurement window judged 2026-12-03 (needs ≥1,000 views). Evidence: tiktok-session/publish-exp013/ (run.log, publish-evidence.json, check-status.json, check.log, check-public.json, check-public.log, screenshots, 06-post-console.json) + traffic-check-exp013/ (traffic-check.json, check.log, screenshots); EXPERIMENT_LOG.md EXP-013 entry written. Runbook note: the check-script copy needed all three fixes again (ID + CAPTION + OUT dir) AND the KNOWN_VIDEO_IDS set needed EXP-012's ID added (the sed copy from EXP-012's check script left EXP-012 out of the known set, which would have shown two "new" IDs). No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f verified against the sync record). Next: produce Day-6 round-6 videos (3 NEW) at the 19:45 run so EXP-014 can publish at the 01:45 run (2026-11-27); EXP-001 judged 2026-11-29, EXP-002/003/004 judged 2026-11-30, EXP-005/006/007 judged 2026-12-01, EXP-008/009/010 judged 2026-12-02, EXP-011/012/013 judged 2026-12-03; M7 performance analysis after the windows close.

- 2026-11-26 ~20:30 UTC — Loop run (19:45): Day-6 round-6 production DONE (coordinator + 6 subagents, pipeline frozen before fan-out, freeze held). `prototype-6/` — EXP-014 trivia round 6 (97.87 s, SHA 63e755c5…), EXP-015 riddle round 6 (92.26 s, SHA 251199c9…), EXP-016 explainer debut "Why is the sky blue?" (82.22 s, SHA 6948bf60…); all PASS (safe-zone 0 failed incl. overlap rule, black/freeze/silence 0, byte-identical reruns, WER 0.016/0.016/0.000; intro, literal frame 0, frame-0 tile, outro, reveal/hold/think frames viewed clean). Slate: one clean single-variable test per video — trivia HOOKS #8 Personal Dare vs EXP-011; riddle HOOKS #1 Direct Question (adapted) vs EXP-012; explainer format debut (new `step` beat kind) vs EXP-008. Third-format decision: explainer debut over facts round 3 (facts already has two unjudged data points; explainer judged buildable from the code). All 13 items fact-checked with primary sources (REPORT.md + FACTCHECK.md); 0 repeats vs rounds 1–5; British-marker grep 0; no pass-rate claims; topic phrases UNEVIDENCED in CSI. **Defects fixed at root cause:** (1) explainer caption × headline overlap, 502/2467 frames — headlines now y=330, last ink ≤y=560 (measured bottoms 558/556/556); (2) checker blind spot — no ("caption","headline") pair, first pass reported PASS despite visible overlap — pair added to layout.check_boxes; new rule: any new text label joins the checker's pair list in the same change. **Superseded SHA, must NOT be published:** explainer first pass 06c7fee9…. Loop-run verification: SHAs recomputed (all three match), ffprobe durations match (97.896/92.255/82.218 s), safe-zone JSONs read directly (2937/2768/2467 frames, 0 failed); WER and frame-viewing figures are the coordinator's (states independent re-verification), not re-run by the loop run. Publish script ready: tiktok-session/publish_exp014.py (VIDEO trivia-quiz-round-6.mp4, OUT publish-exp014, EXP-013 ID 7712476335930674454 in KNOWN_VIDEO_IDS, py_compile OK, diff only intended fields — verified by the loop run; caption character-identical to the trivia script JSON; OUT dir pre-created; docstring fixed to EXP-014). NOT run — EXP-014 publishes at the 01:45 run (2026-11-27), EXP-015 at 07:45, EXP-016 at 13:45. **Watch item:** `git status` in ~/workspace/muse-repo reports "not a git repository" (no .git in the local working copy, confirmed by the loop run) — the next main-chat push must confirm how the local copy syncs to GitHub. No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f). Next: publish EXP-014 at the 01:45 run (2026-11-27), EXP-015 at 07:45, EXP-016 at 13:45; EXP-001 judged 2026-11-29, EXP-011/012/013 judged 2026-12-03, EXP-014/015/016 judged 2026-12-04; M7 performance analysis after the windows close.

- 2026-11-27 ~01:55 UTC — Loop run (01:45): EXP-014 PUBLISHED — trivia round 6, video 7712661808192097559 (https://www.tiktok.com/@thequizteaser/video/7712661808192097559), caption exact, Public, AI label ON verified three ways (chromatic rgb(32,213,236) + blue-toggle screenshot pre-Post; public page "Creator labelled as AI-generated"). Clean first-attempt publish, no challenge, no leftover draft, no script defect. Studio Content listed the new ID + exact caption on the FIRST attempt — the 90 s listing-lag retry added after EXP-009 was not needed; the listing was live within ~12 s. Independent verification (fresh browser, check_exp014_status.py): Studio Content lists the new video first with the exact caption, no leftover draft; public-page check (check_exp014_public.py): caption + AI label. Account now holds FOURTEEN videos. Fourth published video with the frame-0 cover fix. Post-publish traffic check ~01:52 UTC (check_traffic_exp014.py): Analytics last 7 days — views 9 (was 8), profile views 22 (was 18), likes 6 (unchanged), comments 0, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%; search queries no data — the +1 view / +4 profile views are own verification traffic, not audience signal; the reach gate is unchanged; EXP-014 is a fresh probe. EXP-001 confirmed still live via its public page. Per-video top posts (7-day window): EXP-004 2, EXP-001 2, EXP-009 1, EXP-007 1, EXP-005 1; EXP-014 at 0, minutes old. Console capture (360 events) shows only TikTok-side page noise (same class as prior publishes). Measurement window judged 2026-12-04 (needs ≥1,000 views). Evidence: tiktok-session/publish-exp014/ (run.log, publish-evidence.json, check-status.json, check.log, check-public.json, check-public.log, screenshots, 06-post-console.json) + traffic-check-exp014/ (traffic-check.json, check.log, screenshots); EXPERIMENT_LOG.md EXP-014 entry written. Runbook note: the publish-script copy for EXP-015 needed the KNOWN_VIDEO_IDS insertion done BEFORE the global EXP-014→EXP-015 rename (rename first broke the anchor match silently — caught by the assert, no file written); check-script copies needed ID + CAPTION + OUT dir AND EXP-013's ID added to the known set. publish_exp015.py ready (riddle r6, SHA 251199c9… verified, EXP-014 ID in KNOWN_VIDEO_IDS, py_compile OK, diff only intended fields; docstring fixed to EXP-015/riddle round 6) and publish-exp015/ OUT dir pre-created. No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f; the 2026-11-26 ~20:30 watch item stands — local ~/workspace/muse-repo has no .git, so the next main-chat push must confirm how the local copy syncs to GitHub). Next: publish EXP-015 (riddle round 6) at the 07:45 run, EXP-016 (explainer debut) at 13:45; EXP-001 judged 2026-11-29, EXP-011/012/013 judged 2026-12-03, EXP-014/015/016 judged 2026-12-04; M7 performance analysis after the windows close.

- 2026-11-27 ~07:55 UTC — Loop run (07:45): EXP-015 PUBLISHED — riddle round 6, video 7712754560615337238 (https://www.tiktok.com/@thequizteaser/video/7712754560615337238), caption exact, Public, AI label ON verified three ways (chromatic rgb(32,213,236) + blue-toggle screenshot pre-Post; public page "Creator labelled as AI-generated"). Clean first-attempt publish, no challenge, no leftover draft, no script defect. Studio Content listed the new ID + exact caption on the FIRST attempt — the 90 s listing-lag retry added after EXP-009 was not needed; the listing was live within ~12 s. Independent verification (fresh browser, check_exp015_status.py): Studio Content lists the new video first with the exact caption, no leftover draft; public-page check (check_exp015_public.py): caption + AI label. Account now holds FIFTEEN videos. Fifth published video with the frame-0 cover fix. Post-publish traffic check ~07:52 UTC (check_traffic_exp015.py): Analytics last 7 days UNCHANGED from the EXP-014 check — views 9, profile views 22, likes 6, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%; search queries no data — the reach gate is unchanged; EXP-015 is a fresh probe. EXP-001 confirmed still live via its public page. Per-video top posts (7-day window): EXP-004 2, EXP-001 2, EXP-009 1, EXP-007 1, EXP-005 1; EXP-015 at 0, minutes old. Console capture (328 events) shows only TikTok-side page noise (same class as prior publishes). Measurement window judged 2026-12-04 (needs ≥1,000 views). Evidence: tiktok-session/publish-exp015/ (run.log, publish-evidence.json, check-status.json, check.log, check-public.json, check-public.log, screenshots, 06-post-console.json) + traffic-check-exp015/ (traffic-check.json, check.log, screenshots); EXPERIMENT_LOG.md EXP-015 entry written. Runbook note: publish_exp015.py's docstring still carries the stale "publish-exp013/" evidence path — fixed in publish_exp016.py; the traffic-check script needed its docstring time + EXP014_ID variable renamed to EXP015_ID. publish_exp016.py ready (explainer debut, SHA 6948bf60… verified, EXP-015 ID in KNOWN_VIDEO_IDS, py_compile OK, diff only intended fields; caption verified character-identical to prototype-6/explainer-script.json; docstring fixed to EXP-016/explainer debut and the stale publish-exp013 path corrected) and publish-exp016/ OUT dir pre-created. No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f; the 2026-11-26 ~20:30 watch item stands — local ~/workspace/muse-repo has no .git, so the next main-chat push must confirm how the local copy syncs to GitHub). Next: publish EXP-016 (explainer debut) at the 13:45 run; produce Day-7 round-7 videos (3 NEW) at the 19:45 run so EXP-017 can publish at the 01:45 run (2026-11-28); EXP-001 judged 2026-11-29, EXP-011/012/013 judged 2026-12-03, EXP-014/015/016 judged 2026-12-04; M7 performance analysis after the windows close.

- 2026-11-27 ~13:55 UTC — Loop run (13:45): EXP-016 PUBLISHED — explainer debut "Why is the sky blue?", video 7712847605264338198 (https://www.tiktok.com/@thequizteaser/video/7712847605264338198), caption exact, Public, AI label ON verified three ways (chromatic rgb(32,213,236) + blue-toggle screenshot pre-Post; public page "Creator labelled as AI-generated"). Clean first-attempt publish, no challenge, no leftover draft, no script defect. Studio Content listed the new ID + exact caption on the FIRST attempt — the 90 s listing-lag retry added after EXP-009 was not needed; the listing was live within ~12 s. Independent verification (fresh browser, check_exp016_status.py) confirmed Studio Content (new video first, "27 Nov, 8:48 am", Public, 0/0/0, exact caption) + no leftover draft; public-page check (check_exp016_public.py) confirmed caption + AI label ("2m ago", 0/0/0). Account holds SIXTEEN videos. Sixth published video with the frame-0 cover fix. Day-6's 3-video ramp is now COMPLETE (EXP-014 01:47, EXP-015 ~07:47, EXP-016 13:47 UTC, ~6 h spacing). Post-publish traffic check ~13:52 UTC (check_traffic_exp016.py): Analytics last 7 days UNCHANGED from the EXP-015 check — views 9, profile views 22, likes 6, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%; search queries no data — the reach gate is unchanged; EXP-016 is a fresh probe. EXP-001 confirmed still live via its public page. Per-video top posts (7-day window): EXP-004 2, EXP-001 2, EXP-009 1, EXP-007 1, EXP-005 1; EXP-016 at 0, minutes old. Console capture (317 events) shows only TikTok-side page noise (same class as prior publishes). Measurement window judged 2026-12-04 (needs ≥1,000 views). Evidence: tiktok-session/publish-exp016/ (run.log, publish-evidence.json, check-status.json, check.log, check-public.json, check-public.log, screenshots, 06-post-console.json) + traffic-check-exp016/ (traffic-check.json, check.log, screenshots); EXPERIMENT_LOG.md EXP-016 entry written. Runbook note: the check-script copies needed all three fixes again (ID + CAPTION + OUT dir) AND EXP-015's ID added to the known set; the traffic-check script needed its docstring time + EXP015_ID variable renamed to EXP016_ID. No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f). Next: produce Day-7 round-7 videos (3 NEW) at the 19:45 run so EXP-017 can publish at the 01:45 run (2026-11-28); EXP-001 judged 2026-11-29, EXP-011/012/013 judged 2026-12-03, EXP-014/015/016 judged 2026-12-04; M7 performance analysis after the windows close.

- 2026-11-27 ~14:05 UTC — Main chat, on Mohamed's order: PUBLISHING HELD from the local browser. His diagnosis (14:01 UTC): the browser carries a shadowban and the account is dead; 16 videos, 0% For You, all views profile-sourced. No publish from this browser until the operating environment changes — EXP-017/018/019 will NOT go out at the 01:45/07:45/13:45 runs. Resume only from a new operating environment (his real Chrome via the extension) or on his explicit word. Production continues: the 19:45 run produces Day-7 round-7 videos (3 NEW) so videos are ready the moment publishing resumes. No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f).

- 2026-11-27 ~14:42 UTC — Day-7 round-7 videos produced NOW in the main chat (subagent production + coordinator verification), NOT at the 19:45 run: trivia r7 95.28 s (SHA fd45b2b5…, WER 0.000), riddle r7 88.72 s (SHA 69a05401…, WER 0.017), two-truths round 1 (NEW format) 145.76 s (SHA 74ea694c…, WER 0.018); all PASS — safe-zone 0 failed on every frame (2859/2662/4373), black/freeze/silence 0, byte-identical reruns; frame 0 verified non-blank on all three; regression proof: new render.py `ask_style`/`chip_prefix` re-renders round-6 trivia byte-identically (SHA 63e755c5…). Defects caught pre-render: Mercury repeated a round-1 answer (replaced with skin), "metres" ×2 fixed, 2 Merriam-Webster definitions corrected to exact wording. Environment note: venv-inspection has no Pillow — render.py runs under system python3 (round-6 precedent); do not install into shared venvs during parallel production. Full record: prototype-7/REPORT.md + FACTCHECK.md. NOT published — publishing HELD (STATE.md item 22); no EXP numbers assigned; no push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f). Next: 19:45 run must NOT duplicate production — M7 analysis prep; EXP-001 judged 2026-11-29.

- 2026-11-27 ~15:16–15:23 UTC — Main chat, on Mohamed's orders: (1) MOVE the account out of the dead browser — the session was loaded into a FRESH local profile (tiktok-session/profile2/, script move_session.py, evidence move-verification.json): home and @thequizteaser pages show logged in, no challenge, but Studio and Upload redirect to /login — the session does NOT fully transfer to a fresh profile (the working surfaces demand login). Old profile retired, NOT deleted (backup on disk). (2) RESET the Fes cloud browser and move the account to it — cloud browser Environment 1, 15:20–15:23 UTC: the full settings clear could not be executed in the controlled window (chrome:// navigation rejected, shortcuts blocked), but every location check (reload, fresh tab, cache-busting query ipinfo.io/json?reset-check=20261127) shows the SAME IP 104.29.199.94, Fes, Fes-Meknes, MA, Africa/Casablanca — the reset changed nothing, because the location comes from the connection, not stored data. The move to the cloud browser is therefore not a fix, and it has no login path from this side (no TikTok password — Google-registered; the factory never logs in as the owner; the key file cannot be handed to the cloud browser). Publishing remains HELD; production (prototype-7) is complete; 19:45 run must NOT duplicate production — M7 analysis prep. No push (loop rule; pending files now 60 with prototype-7; last pushed 8fa1863f).

- 2026-11-27 ~15:40 UTC — Full-profile MOVE completed (research run, on Mohamed's 15:16 order "move the account from the dead browser"): profile/ COPIED to tiktok-session/profile3/ (326M; original untouched as backup), launched as the publish scripts launch it (move_session_full.py; evidence move-full/move-verification-full.json + screenshots). VERIFIED: home logged in + feed, profile OWNER view ("Edit profile"), Studio loads (7-day: views 9, profile views 22, likes 6, comments 0, shares 1, $0.00; recent post EXP-016), Upload shows "Select video to upload" — no login redirect, no challenge anywhere. The 15:16 cookies-only move to profile2 failed because the session lives in profile state (IndexedDB/localStorage), not in the 27 exported cookies alone. Account is now OUT of the dead browser. PUBLISHING STILL HELD — resume from profile3 only on his explicit word; publish scripts must be re-pointed profile/ -> profile3/ before any resume. Next: 19:45 run must NOT duplicate production — M7 analysis prep; EXP-001 judged 2026-11-29.

- 2026-11-27 ~16:21 UTC — Main chat, on Mohamed's explicit word (~16:18 UTC, tapped "resume publishing from the new browser"): PUBLISHING RESUMED from profile3. EXP-017 PUBLISHED — trivia round 7, video 7712887068887715094 (https://www.tiktok.com/@thequizteaser/video/7712887068887715094), caption exact, Public, AI label ON verified three ways (chromatic rgb(32,213,236) + public page "Creator labelled as AI-generated"). Clean first-attempt publish from the new browser, no challenge, no login redirect, no leftover draft, no script defect. Studio Content listed the new ID + exact caption on the FIRST attempt. Independent verification (fresh browser from profile3, check_exp017_status.py + check_exp017_public.py): Studio Content lists the new video first with the exact caption, no leftover draft; public page confirms caption + AI label. Account now holds SEVENTEEN videos. Post-publish traffic check ~16:25 UTC (check_traffic_exp017.py): Analytics last 7 days — views 9, profile views 23 (was 22; +1 is own verification traffic), likes 6, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%; search queries no data — EXP-017 at 0 views, minutes old: NOT a verdict on the new browser; first reach read at the 19:45 run. EXP-001 confirmed still live via its public page. publish_exp018.py ready (riddle round 7, SHA 69a05401… verified, EXP-017 ID in KNOWN_VIDEO_IDS, py_compile OK, diff only intended fields, caption verified character-identical to prototype-7/riddle-script.json; profile3 launch) and publish-exp018/ OUT dir pre-created — the 19:45 run publishes EXP-018, re-checks traffic, then M7 analysis prep. EXP-019 (Two Truths) BLOCKED until the "it rains glass" line carries the NASA "possibly" qualifier (script fix + re-render). profile/ RETIRED — never publish from it again. No push (loop rule; pending files now 60 with prototype-7; last pushed 8fa1863f). Next: EXP-018 at 19:45; EXP-001 judged 2026-11-29; EXP-014/015/016/017 judged 2026-12-04.

- 2026-11-27 ~16:29 UTC — Main chat, on Mohamed's direct order (~16:28 UTC, "publish a test video now, direct"): EXP-018 PUBLISHED as an EXCEPTION to the schedule — riddle round 7, video 7712889259413261590 (https://www.tiktok.com/@thequizteaser/video/7712889259413261590), caption exact, Public, AI label ON verified three ways (chromatic rgb(32,213,236) + public page "Creator labelled as AI-generated"). Clean first-attempt publish from profile3, no challenge, no login redirect, no leftover draft, no script defect. Studio Content listed the new ID + exact caption on the FIRST attempt. Independent verification (fresh browser from profile3, check_exp018_status.py + check_exp018_public.py): Studio Content lists the new video first with the exact caption, no leftover draft; public page confirms caption + AI label. Account now holds EIGHTEEN videos. Published only ~8 minutes after EXP-017 (16:21) — far tighter than the ~6 h spacing guard; his decision, recorded as a risk to watch (rapid-fire publishing is a practitioner-listed bot signal). Post-publish traffic check ~16:33 UTC (check_traffic_exp018.py): Analytics last 7 days UNCHANGED — views 9, profile views 23, likes 6, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%; search queries no data — EXP-017/018 at 0 views, minutes old: NOT a verdict on the new browser; first reach read at the 19:45 run. EXP-001 confirmed still live via its public page. EXP-019 (Two Truths) BLOCKED until the "it rains glass" qualifier fix + re-render. No push (loop rule; pending files now 60 with prototype-7; last pushed 8fa1863f). Next: traffic re-check + M7 prep at 19:45; EXP-001 judged 2026-11-29; EXP-014/015/016/017/018 judged 2026-12-04.

- 2026-11-27 ~17:05 UTC — Restudy file update (Phase 0 + Phase 1, restudy §5; spec research/restudy-2026-11-27.md): OPERATIONS.md gained the automation-conflict rule (Playwright publishing prohibited by TikTok, every publish a known-policy-risk action), the impressions caveat (never claim '0 impressions'), and the sub-hour-spacing freeze; STATE.md header updated, item 22 rewritten as the current plan (browser-profile test VOID, deletion confirmed 17:03 UTC and in execution by a separate agent, §6.1 preservation IN PROGRESS not done, 19:45 run must NOT do the EXP-017/018 traffic re-check — verify 0 videos + M7 prep, EXP-019 blocked), Pending push recounted to 65 files (60 + restudy + HOOKS.md + DIAGNOSIS.md + ADVANTAGE.md + ACCOUNT_ACCESS.md); LEARNING.md fixed the stale NONE intro, removed the withdrawn D12 citations, added the restudy rules section (automation prohibition + the 11-item 'not published by TikTok' list + demoted hypotheses + M7 re-scope), added M1 rules 8 (impressions) and 9 (regional Rewards threshold), corrected M6's search-evidence statement, reworded M6 rule 4 (Manage Keywords recording only), and re-scoped the M7 queue row; EXPERIMENT_LOG.md gained the Distribution section (unfalsifiable at n≈0, win rule is the factory's own standard, EXP-017/018 VOID, 8-minute gap deviation, 'Content under review / Private' artefact, §6 deletion verdict) and the EXP-006 HOOKS #8 correction (The Personal Dare, not 'The Impossible Object'); PRE_PUBLISH_CHECKLIST.md item 5 now prescribes M6 150–300 chars (41–80 is H-CT-1 only), item 14 strengthened with the §6 deletion verdict, new blocking item 16 (no factual overstatement — twotruths qualifier) and item 17 (Content Check Lite attempt); HOOKS.md notes all 8 patterns unjudgeable until distribution exists; DIAGNOSIS.md refreshed (18 videos, 9 views, DM known, region notice, 3/day ramp, account type still UNKNOWN, monetisation stale) + subtitle band corrected to y 700–830; ADVANTAGE.md §10 refreshed (account exists, diagnosed, 18 videos, deletion in execution); ACCOUNT_ACCESS.md names the Playwright pipeline as the exception to 'legitimate surfaces only' (§9 refreshed). DESIGN_RULES.md needed no edit (Rule 5 already resolves description length in favour of M6; Rule 1 already says y 700–830). No GitHub push (loop rule; pending files now 65; last pushed 8fa1863f). No account action taken by this update — deletion is executed by a separate agent.

- 2026-11-27 ~17:51 UTC — Deletion COMPLETE (Mohamed's order 16:42 UTC, confirmed 17:03 UTC after the consequences + restudy verdict were stated): all 18 videos (EXP-001..018) deleted one by one, newest first, 17:20–17:51 UTC, each verified dead via its public URL on the first attempt; final verification 17:57 UTC: Studio Content 0 rows ("No posts yet"), 18/18 public URLs dead, profile 0 video links; no challenge, CAPTCHA, block, or failure at any point. Preservation per restudy §6.1 COMPLETE 17:17:49 UTC (Studio Content table, Analytics last 7 days: views 9, profile views 23, likes 6, comments 0, shares 1, $0.00, profile 100% / For You 0%; Monetization: Creator Rewards "Ineligible"; public profile + video pages; gaps: region notice not present at capture, inbox not capturable as a distinct list). Evidence: ~/workspace/tiktok-session/delete-all-2026-11-27/ (deletion.json, DELETION_LOG.md, preservation/). Restore window: deleted posts restorable from the recently-deleted folder up to 30 days (~2026-12-27); web-Studio restore NOT verified — do not promise a restore. Account now holds ZERO videos; the browser-profile test is VOID. Next: 19:45 run verifies 0 videos + M7 prep only; EXP-019 stays blocked. No push (loop rule; pending files now 65; last pushed 8fa1863f).

- 2026-11-27 ~18:51 UTC — Main chat, on Mohamed's order "تابع نشر" (~18:40 UTC): EXP-019 PUBLISHED — Two Truths and a Lie round 1, video 7712925830590205207 (https://www.tiktok.com/@thequizteaser/video/7712925830590205207), caption exact (199 chars, 5 hashtags), Public, AI label ON verified three ways (chromatic rgb(32,213,236) + public page "Creator labelled as AI-generated"). First video after the account was emptied (all 18 deleted 17:51 UTC). The round-4.1 defect was fixed first: spoken line now carries NASA's "possibly" qualifier ("scientists think it rains glass") — script fix + full re-render (new SHA eb690f4b…, 146.76 s, WER 0.021, safe-zone 4403 frames 0 failed, byte-identical reruns; old SHA 74ea694c… preserved as SUPERSEDED). Clean first-attempt publish from profile3, no challenge, no login redirect, no leftover draft. Independent verification (fresh browser from profile3, check_exp019_status.py + check_exp019_public.py): Studio Content lists the new video first with the exact caption; public page confirms caption + AI label. Post-publish traffic check ~18:53 UTC (check_traffic_exp019.py): Analytics last 7 days — views 9, profile views 23, likes 6, comments 0, shares 1, $0.00 (residual totals from the deleted videos); Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%; per-video analytics "No top posts". EXP-019 at 0 views, minutes old — NOT a verdict; first reach read at the 19:45 run. Account now holds ONE video. No push (loop rule; pending files now 65; last pushed 8fa1863f). Next: 19:45 run verifies EXP-019 live + traffic read + M7 prep; EXP-019 judged 2026-12-04.

- 2026-11-27 ~19:55 UTC — Loop run (19:45): EXP-019 verified LIVE + first reach read (R1) + M7 prep. Verification (subagent, three fresh-browser launches from profile3, read-only): Studio Content exactly 1 row — video 7712925830590205207 (EXP-019) only, caption exact, Public, "27 Nov, 1:51 pm", 02:26, 0/0/0; no unsaved-draft banner; none of the 18 deleted EXP-001..018 IDs appear. Public page: caption exact, "Creator labelled as AI-generated", "57m ago", 0/0/0. Analytics last 7 days IDENTICAL to the 18:53 baseline — views 9, profile views 23, likes 6, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%; "No top posts" — zero movement in ~1 h; all totals residual from the deleted videos. EXP-001 spot-check still dead ("Video currently unavailable"). No challenge, CAPTCHA, or login redirect. Minor observation: Messages nav badge 4 (was 3 at 18:53) — unread-count change only, nothing opened or acted on. **Verdict: EXP-019 LIVE, account holds exactly ONE video, For You still 0% at ~1 h — NOT a branch trigger** (a 0 at ~1 h is expected). M7 prep DONE: research/tiktok-m7-performance-analysis-2026-11-27.md — the re-scoped decision tree (restudy Phase 3 adapted: EXP-017/018 browser-profile test VOID, EXP-019 is the live Two Truths probe), read-out points R1–R4, Branch A/B, the five remaining Phase 2 tests in order, and the EXP-019 measurement protocol (judged 2026-12-04, needs ≥1,000 views, conditional on distribution). No second video published; no EXP-017/018 re-check; no duplicate round-7 production. Evidence: tiktok-session/verify-exp019-1945/ (check-status.json, check-public.json, traffic-check.json, screenshots, NOTES.md) + the three _1945 check scripts. EXPERIMENT_LOG.md EXP-019 entry updated with the R1 read. No push (loop rule; pending files now 66; last pushed 8fa1863f). Next: R2 traffic read at the 01:45 run (2026-11-28, ~7 h after publish); first branch-capable read R3 at ~24 h (2026-11-28 ~19:45 run); EXP-019 judged 2026-12-04.

- 2026-11-28 ~01:55 UTC — Loop run (01:45): R2 traffic read (EXP-019 ~7 h, EXP-020 TikTok R1 ~1 h) + M7 §4.1. Three fresh-browser launches from profile3, read-only (scripts check_exp019_exp020_status_r2.py / check_exp019_exp020_public_r2.py / check_traffic_exp019_r2.py — copies of the _1945 scripts, OUT dir changed, EXP-020 ID/caption added; TZ America/New_York override carried). Studio Content exactly 2 rows — EXP-020 (7713019135738907926, "27 Nov, 7:53 pm", 02:13, 1/0/0) + EXP-019 (7712925830590205207, "27 Nov, 1:51 pm", 02:26, 0/0/0), both captions exact, both Public, no draft banner, none of the 18 deleted IDs appear; the 1 view on EXP-020's row is own verification traffic, NOT audience signal — the account-level Analytics total did NOT move (still 9), so row count and overview total are recorded unreconciled. Public pages: both captions exact + AI labels, EXP-019 "6h ago" 0/0/0, EXP-020 "56m ago" 0/0/0; EXP-001 spot-check still dead; nav badges unchanged (Messages 4, Activity 2). Analytics last 7 days IDENTICAL to the R1 baseline — views 9, profile views 23, likes 6, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%; search queries no data; per-video "No top posts" — zero movement in ~6 h. No challenge/CAPTCHA/login redirect. Relay proxy was dead at run start (pid gone, nothing on 18081) — ensure_relay() restarted it inside the first script. **Verdict: EXP-019 LIVE, EXP-020 LIVE, account holds exactly TWO videos; For You still 0% at ~7 h — NOT a branch trigger** (a 0 at R2 weakens nothing by itself). Gap: YouTube R1 for EXP-020 (~01:58 UTC) NOT done — the YouTube batch-3 browser task was still running in the cloud browser at the R1 window and batch 4 started immediately after (one browser job at a time); the 07:45 run does the YouTube R2 read (~07:58) and notes the missed R1. Also recorded this run from the main-chat browser tasks: YouTube channel keywords updated to the new 12-keyword vidIQ list + playlist renamed to "Synonyms Quiz — Can You Find the Synonym?" (task cc799140, DONE 01:44 UTC; Studio counter showed 200/500 vs the requested 193 chars, saved list matches exactly); YouTube batch 3 SCHEDULED 6/19 (EXP-015 7okJWLIB3C8 Dec 1 09:00 UTC, EXP-014 z3mH6-Ht-Ys Dec 1 17:00 UTC; both thumbnails corrected from auto answer frames to title cards); batch 4 started ~01:53 UTC (browser-task:d92267d7). Evidence: tiktok-session/verify-exp019-r2/ (check-status.json, check-public.json, traffic-check.json, screenshots, NOTES.md); EXPERIMENT_LOG.md EXP-019 (R2) + EXP-020 (TikTok R1) entries; research/tiktok-m7-performance-analysis-2026-11-27.md §4.1 + §7. No push (loop rule; pending files still 66; last pushed 8fa1863f). Next: YouTube R2 reads (EXP-019 + EXP-020) at the 07:45 run; R3 traffic read at the 19:45 run (2026-11-28, ~24 h after EXP-019 publish) — the first branch-capable read; EXP-019 judged 2026-12-04.

- 2026-11-28 ~08:05 UTC — Loop run (07:45): R2.5 traffic read + YouTube R2 + Dailymotion playback check. TikTok (local browser profile3, read-only; scripts check_traffic_exp019_0745.py + 2 engagement follow-ups; evidence ~/workspace/tiktok-session/verify-exp019-0745/): Studio Content exactly 2 rows — EXP-020 (02:13, "27 Nov, 7:53 pm", Public, 2/1/2) + EXP-019 (02:26, "27 Nov, 1:51 pm", Public, 1/1/1), both captions exact + AI labels; Analytics last 7 days IDENTICAL to the R1/R2 baseline (views 9, profile views 23, likes 6, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%). Engagement identification (Activity page ~08:02 UTC): ALL new engagement is tahefiz — Mohamed's own account (3 @-mention comments + 2 likes, ~3h ago); no audience signal. NEW system notification: TikTok asks to confirm the account region after US activity — first seen now; NO action taken, region stays UK untouched per his standing rule. For You still 0% at ~13 h — NOT a branch trigger. YouTube R2 (cloud task b1c044d0, ~07:48–07:50 UTC): EXP-020 Short gRV-BoTXk28 — 14 views (13 on another screen), 0/0/0, Shorts feed 100%, search 4 impressions / 0 views; retention 42.9% stayed; watch-time numbers internally inconsistent (unreliable, re-read at R3). First paired signal: same video IS shown in the Shorts feed on YouTube while TikTok shows 0% For You — no platform verdict before 3 paired videos. EXP-019 YouTube still Scheduled 2026-11-29 09:00 UTC. Dailymotion playback STILL FAILING ~5.5 h after upload on both videos ("Unable to play media" / "Playback error"; durations/AI/Monetized/schedules all correct) — "still encoding" hypothesis weakened; re-check at the 13:45 run before EXP-020 goes public 17:00 UTC. Facebook: no extra attempt this run (warmup cron owns the cadence, next 08:31 UTC). Instagram SEO settings task (5aa63f1e) still unaccounted for — window gone, no handoff arrived. EXPERIMENT_LOG.md (EXP-019 R2.5 + EXP-020 entries), M7 §4.2, STATE.md (item 24) updated. No push (loop rule; pending files still 66; last pushed 8fa1863f). Next: Dailymotion re-check at the 13:45 run; R3 traffic read at the 19:45 run (first branch-capable read); YouTube R3 + EXP-019 YouTube publish check Nov 29.

- 2026-11-28 ~14:46 UTC — Loop run (13:45): Dailymotion playback investigation COMPLETE. (1) Playback re-check (browser-task:acebc482, 13:46–13:51 UTC): EXP-020 (xc0nf6a) + EXP-019 (xc0ngpu) STILL fail at ~11.5 h — public page AND Studio preview as owner, "Playback error / Please check your internet connection" (Report IDs per attempt); control video (beIN SPORTS xc0rijm) plays in the same browser — the failure is specific to our channel's uploads. Studio shows NO processing status and NO error; durations + thumbnails exist. "Still encoding" DEAD. (2) Encoding investigation (local): both masters decode cleanly end-to-end, zero ffmpeg errors, SHAs match (EXP-020 a3155a5b…, EXP-019 eb690f4b…); H.264 High L3.1, 720×1280 30 fps, yuv420p, +faststart; AAC-LC mono 24 kHz; exactly Dailymotion's recommended format; the same files play on TikTok and YouTube. (3) DECISION (mine, reversible): neither video goes public unplayable — browser task a0c97535 (13:54–14:11 UTC) CANCELLED both scheduled publishes (verified in Studio list 13:56 UTC: both PRIVATE, no schedule; nothing deleted, nothing else changed). (4) Diagnostic chain, all private test videos, AI label as noted: TEST 1 same-file re-upload xc0s0je fails identically at 14:09–14:10 UTC — NOT a one-off upload failure. TEST 2 audio-fixed variant (prototype-8/synonyms-round-1-test-audio48k.mp4, SHA ef03c0d9…, video byte-copied, AAC-LC 48 kHz stereo 128 kbps) uploaded as xc0s4h2, fails identically at 14:26–14:28 UTC — AUDIO HYPOTHESIS DEAD (Dailymotion's documented 44.1 kHz stereo guidance was secondary/2015-sourced, not confirmed-current). TEST 3 trivial clip (prototype-8/test-pattern-10s.mp4, SHA 02ccad80…, 10 s 1280×720 landscape, AI label OFF) uploaded as xc0s8qi, fails identically at 14:45–14:46 UTC — FACTORY FILES FULLY EXONERATED; the failure affects ANY new video on this channel: account/channel-level or Dailymotion-side. Caveat: TEST 3 checked ~12 min after save. Open hypotheses (unproven): Partner-upgrade onboarding hold, payment-details (Tipalti) gating, silent account restriction. Do NOT upload the back catalogue until a test video plays; the three test videos stay Private, deletable later. STATE.md (dated entry + item 25 + pending-push note incl. stale-66-count warning), EXPERIMENT_LOG.md (EXP-020 Dailymotion entries), and research/dailymotion-checklist-2026-11-28.md (Part D) updated. No push (loop rule; last pushed 8fa1863f; pending list needs re-derivation before pushing — many 2026-11-28 research files were never added to it). Facebook warmup 14:31 run tried the confirmation link via the Gmail connector — same generic error (see memory log). Instagram SEO task (5aa63f1e) still unaccounted for. Next: 19:45 run re-checks all three test videos at ~5 h; if still failing, contact Dailymotion support with the Report IDs; R3 traffic read (~24 h after EXP-019 publish, first branch-capable read); YouTube R3 for EXP-020 (~00:58 Nov 29); EXP-019 YouTube publish check (scheduled Nov 29 09:00 UTC).

- 2026-11-28 ~19:58 UTC — Loop run (19:45): R3 traffic read (first branch-capable read) + Dailymotion re-check + support contact. TikTok (local browser profile3, read-only; scripts check_traffic_exp019_r3.py + check_exp019_exp020_status_r3.py + check_exp019_exp020_public_r3.py + check_engagement_followup_r3.py — copies of the 07:45/R2 scripts, OUT dir verify-exp019-r3; evidence ~/workspace/tiktok-session/verify-exp019-r3/): Studio Content exactly 2 rows — EXP-020 (02:13, "27 Nov, 7:53 pm", Public, 4/1/2) + EXP-019 (02:26, "27 Nov, 1:51 pm", Public, 1/1/1), both captions exact + AI labels; Analytics last 7 days — views 10 (was 9), profile views 31 (was 23), likes 6, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%; per-video "No top posts" — the +1 view / +8 profile views are own verification traffic. EXP-001 spot-check: public script's spot-check hit a 90 s page-load timeout (transient); retried immediately — "Video currently unavailable" confirmed. Activity ~19:52 UTC: NO new engagement since R2.5 — same tahefiz entries only (3 @-mention comments + 2 likes, ~15 h ago); no audience signal. Region-confirmation notification still present; NO action taken, region stays UK. Nav badges unchanged (Messages 4, Activity 7). No challenge/CAPTCHA/login redirect. **BRANCH B TRIGGERED** (M7 §4.3): EXP-019 at 0% For You at ~24 h; the Two Truths probe also fails (n=1 for the format). **DECISION (Branch B option (a)):** 72 h TikTok publishing pause from the last publish (EXP-020, 2026-11-28 00:53 UTC) — no TikTok publish before 2026-12-01 00:53 UTC; re-test = trivia round 8 (EXP-021) at the Dec 1 01:45 run, +24 h read Dec 2. The pause is a test, not a fix; the automation conflict stays on the record. Option (c) (escalate the central bind) folded into the next natural message to Mohamed, together with the owed Facebook warmup correction (the 03:11 refusal message was wrong — the job exists and is running). Dailymotion (cloud task 5db8251b, 19:47–19:54 UTC): all three test videos STILL FAIL at ~5–6 h — public page AND Studio preview, same "Playback error" on all six checks; control video (xc0ub8e) plays in the same browser; time loophole CLOSED. Latest Report IDs: xc0s0je public 1k8hr5r7s164b479d78 / Studio 1k8hrdddo2286cdb237; xc0s4h2 public 1k8hr9hh80968e1d7a0 / Studio 1k8hrekeoa2bdaac193; xc0s8qi public 1k8hrapq93e62e35f46 / Studio 1k8hrfqn938ca6c69b0. Support ticket #4682804 OPEN (cloud task 3e57468c, 19:55–19:58 UTC; faq.dailymotion.com → contact us → new request, Dailymotion Studio / Issue / Media Management; requester The Quiz Teaser; "Your request was successfully submitted"; ticket page re-opened and verified: https://faq.dailymotion.com/hc/en-us/requests/4682804). Submitted in Arabic — substance verbatim; do NOT re-submit (duplicate). No video/setting changed, no payment. Do NOT upload the back catalogue until a test video plays. Facebook warmup log checked: 5 runs, all "error persists", latest 17:39 UTC; next run ~20:39 UTC; no loop-run attempt added; mail.google.com approval card still pending (Mohamed told 11:43 UTC); confirmation link expires ~2026-11-30 08:57 UTC. Instagram SEO settings task (5aa63f1e) still unaccounted for — window gone, no handoff arrived; do not re-run blindly. M7 §4.3, EXPERIMENT_LOG.md (EXP-019 R3 + EXP-020 entries), STATE.md (item 26 + dated entry + pending-push note) updated. No push (loop rule; pending files still 66, stale — re-derive before pushing; last pushed 8fa1863f). Next: Nov 29 01:45 run — YouTube R3 for EXP-020 + EXP-010 YouTube retry; Nov 29 13:45 run — EXP-019 YouTube publish check; Nov 30 19:45 run — round-8 production; Dec 1 01:45 run — re-test publish (trivia round 8, EXP-021).

- 2026-11-29 ~02:21 UTC — Loop run (01:45): EXP-021 TikTok R1 read + YouTube batch (EXP-021 Short published, EXP-010 scheduled, EXP-020 R3) + EXP-022 production. (1) TikTok R1 (~01:49 UTC, local browser profile3, check_exp021_r1.py, evidence verify-exp021-r1/): EXP-021 LIVE, caption exact, AI label on, Public, 0/1/0 (the 1 like is tahefiz); Analytics last 7 days unchanged (views 10, profile views 31, likes 6, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%) — no distribution change at +1.5 h, as expected; Branch B re-test judged at R3 (Nov 30 01:45 run). (2) YouTube (browser-task:d807cfcd, 01:48–02:03 UTC): EXP-021 Short PUBLISHED https://youtube.com/shorts/sS5jTjFvBIs (no daily-limit alert — reset worked; title/description/tags/playlist exact, Public; thumbnail deviation — the 3 auto options had no title-card frame, worker chose "YOUR SCORE?"; 5th such deviation, needs a custom-upload path); EXP-010 SCHEDULED https://youtube.com/shorts/cjD_FMLuMpU for Dec 3 17:00 UTC with custom thumbnail geography-thumb-t2s.jpg; EXP-020 YouTube R3 (~02:01 UTC): 24 views (was 14), 2.4 h watch time, 0/0/0, traffic Shorts feed 14 / search 4 / Other 7, viewed vs swiped 54.6%/45.4%, channel subs 1 (was 0). Paired video #3 COMPLETE — minimum 3 pairs met. (3) EXP-022 production (subagent, prototype-10/): trivia round 9, 110.46 s, SHA 565f3f5f…, upgrades 1–3 (A/B/C/D options, question-as-frame-0, 7 questions, spoken explanations out); verified independently by the loop (SHA + duration + safezone.json 3314/0 re-read; prototype-9 untouched). CORRECTION: the report's "13.6 s/question, 33% denser" excludes intro/outro — honest overall is 15.8 s/question vs 20.3 (22% denser); ~90 s target not reached (110.46 s, structural). Defects fixed in production: intro-title/caption strike (133/3314 fail → 0), ding masking one-word answers (WER 0.075 → 0.050). NOT published; publish at the 07:45 run. STATE.md (items 27 DONE, 28 CURRENT + dated entries + pending-push note), EXPERIMENT_LOG.md (EXP-010/020/021 YouTube + EXP-021 R1) updated. No push (loop rule; pending files re-derived in STATE.md — 66-count stale; last pushed 8fa1863f). Next: 07:45 run — publish EXP-022 on TikTok + EXP-021 TikTok R2 + YouTube R2 for the EXP-021 Short; 13:45 run — EXP-019 YouTube publish check (scheduled Nov 29 09:00 UTC); Nov 30 01:45 run — EXP-021 TikTok R3 (Branch B re-test read).

- 2026-11-29 ~08:05 UTC — Loop run (07:45): EXP-022 PUBLISHED on TikTok — trivia round 9, video 7713497499562003734 (https://www.tiktok.com/@thequizteaser/video/7713497499562003734), published 07:49:58 UTC, caption exact (199 chars, 5 hashtags), Public, AI label ON verified three ways (chromatic rgb(32,213,236) + blue-toggle screenshot pre-Post; public page "Creator labelled as AI-generated"). Clean first-attempt publish, no challenge, no leftover draft, no script defect. Publish script publish_exp022.py written from publish_exp021.py (diff only the intended fields; py_compile OK; EXP-021 ID 7713378829582142742 added to KNOWN_VIDEO_IDS; OUT dir pre-created). ~7 h 40 min spacing from EXP-021's 00:09 publish — the ~6 h spacing guard holds. Independent verification (fresh browser, check_exp022_status.py): Studio Content lists exactly 4 videos (EXP-022 first), EXP-022 caption present, no draft banner; new_ids empty. Account now holds FOUR videos. The publish script's "Created on" snippet again showed ['Content under review', 'Private', '0'] — the known text-slice artefact, not the visibility; the R2 read's Studio Content row shows Public. EXP-021 TikTok R2 read ~07:52–07:55 UTC (+7.5 h; check_exp021_r2.py, verify-exp021-r2/): EXP-021 LIVE, Public, 0 views / 1 like (tahefiz, owner's account) / 0 comments; Analytics last 7 days UNCHANGED (views 10, profile views 31, likes 6, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%, Following 0%, Sound 0%); per-video "No top posts". Studio Content rows: EXP-022 0/0/0, EXP-021 0/1/0, EXP-020 5/1/2, EXP-019 1/1/1 — all own verification traffic. Verdict: no distribution change at R2 — expected, NOT a branch trigger; the Branch B re-test is judged at R3 (+24 h, Nov 30 01:45 run). YouTube SEO routine applied to EXP-022's Short from the start (first video built this way): title vidIQ-scored 92/100 ("General Knowledge Quiz | 7 Questions — Most People Miss #5 (Double Points Finale)"; the "Knowledge Quiz" lead variant also scored 92 — tie, so the established lead phrase was kept); description with per-question timestamps (Q1 0:07 … Q7 1:27) + 5 topic hashtags + standard tail; custom thumbnail prototype-10/trivia-quiz-round-9-thumb-t2s.jpg (720×1280 frame grab at t=2 s, question-as-frame-0, NOT an auto frame); SRT prototype-10/trivia-quiz-round-9.srt (16 cues from script timings). Browser task 43d33e6b RUNNING (cloud browser): EXP-021 Short R2 read (sS5jTjFvBIs) + EXP-022 Short upload with the routine — result lands as a handoff; STATE.md/RUNLOG.md get the final update when it does. Runbook notes: (a) the check-script copy needed the EXP-019 ID added to KNOWN_VIDEO_IDS — it had been missing from the copied set (would have shown EXP-019 as "new"); fixed in check_exp022_status.py. (b) A docstring-replacement helper using str.index('"""', 3) mis-slices (it finds the OPENING quotes) — use a regex for the first """...""" block instead. EXPERIMENT_LOG.md updated (EXP-021 R2 + new EXP-022 section). No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f). Next: Nov 29 13:45 run — EXP-019 YouTube publish check (scheduled Nov 29 09:00 UTC) + EXP-019 Facebook Reel + EXP-022 TikTok R2 read (~+6 h); Nov 30 01:45 run — EXP-021 TikTok R3 (Branch B re-test); Nov 30 07:45 run — EXP-022 TikTok R3.

- 2026-11-29 ~08:15 UTC — Loop run (07:45) handoff: YouTube browser task 43d33e6b DONE (ran 07:56–08:13 UTC). JOB 1 — EXP-021 Short R2 (~08:00 UTC, +6 h): Short sS5jTjFvBIs, 28 views (was 0 at publish), 0.4 h watch time, avg view duration 1:23, avg percentage viewed 82.1%, 0 likes, 0 comments, 0 subs gained, 0 views in the last 60 min; viewed vs swiped away 46.9% / 53.1%; traffic Shorts feed 27 (96.4%), Other YouTube features 1 (3.6%), search 0 views (17 impressions, 0% CTR), Browse 0; retention not ready (up to 2 days); channel subs 1. Processing-lag discrepancies recorded as shown (overview data current as of 07:21 UTC; overview traffic card "not enough data" vs Reach tab detail; watch time 0.4 h < 28 × 1:23). JOB 2 — EXP-022 Short PUBLISHED: https://youtube.com/shorts/x7JsQ9d26GU, ID x7JsQ9d26GU, 1:51, 29/11/2026, Public, 0/0/0 at check; title, description (verbatim incl. timestamps + hashtags), 5 tags, playlist, not-kids, AI "No", EN-US, Entertainment, custom thumbnail (Q1, no answer, NO auto frame), SRT subtitles published and showing on the public player — all verified on the public page AND Studio details; video plays publicly. ONE deviation: "We encountered a problem while saving your video and will retry in one second" appeared twice at Publish and the button was temporarily disabled — the publish had executed server-side (Content list Public + 29/11/2026, details matching); the stuck dialog was closed via "Discard changes" AFTER verifying server state, then re-verified still Public. No daily-limit alert, no identity verification, no monetization activation. First Short built with the full YouTube SEO routine from the start. Paired video #4 is now COMPLETE (TikTok + YouTube). EXPERIMENT_LOG.md updated (EXP-021 YouTube R2 + EXP-022 YouTube publish). No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f). Next: Nov 29 13:45 run — EXP-019 YouTube publish check + EXP-019 Facebook Reel + EXP-022 TikTok R2 read; Nov 30 01:45 run — EXP-021 TikTok R3 (Branch B re-test).

- 2026-11-29 ~13:47–14:07 UTC — Loop run (13:45): EXP-022 TikTok R2 read + YouTube EXP-019 publish check + Dailymotion re-test + local discrimination test (first attempt). (1) TikTok R2 (~13:47–13:49 UTC, local browser profile3, check_exp022_r2.py, evidence verify-exp022-r2/): EXP-022 LIVE, Public, 0/0/0; Analytics last 7 days UNCHANGED (views 10, profile views 31, likes 6, comments 0, shares 1, $0.00; Personal profile 100%, For You 0%) — no distribution change at +6 h, expected, NOT a branch trigger; EXP-022 R3 judged Nov 30 07:45 run. (2) YouTube EXP-019 publish check + Dailymotion re-test (cloud browser task 2586c9ee, 13:50–14:00 UTC, read-only): EXP-019 Short UXPYQilfjMc PUBLIC (Studio Content → Shorts, 29/11/2026, 9 views, 0 comments, 2:27; public page plays, audio heard) — paired video #2 complete on YouTube; exact publish hour not verifiable from the list. Dailymotion: all three test videos STILL FAIL on private links + Studio previews, every attempt, no partial playback; fresh Report IDs (xc0s0je private 1k8jp9gn3087ca6af4c / Studio 1k8jp7lbm1583d47678; xc0s4h2 private 1k8jpdhj8808c966128 / Studio 1k8jpc6g10efd6292c2; xc0s8qi private 1k8jph06n4d9716aec2 / Studio 1k8jpfl83064df86552). CONTROL: unrelated public video xc0z282 (Medi1TV) fails identically in the same browser (1k8jpjpca087dde5fe5) — failure NOT specific to our videos/files. Ad blocker: no visible evidence. Nothing uploaded; ticket NOT re-sent. (3) Local discrimination test (check_dailymotion_local.py): INCONCLUSIVE — page.goto timed out at 90 s twice on xc0z282. BOOKKEEPING GAP: this run updated EXPERIMENT_LOG.md only — STATE.md/RUNLOG.md were never updated; the browser-task result sat unseen until the 19:45 run folded it in. No push (loop rule; pending files listed in STATE.md; last pushed 8fa1863f). Next: Nov 30 01:45 run — EXP-021 TikTok R3 (Branch B re-test) + EXP-022 YouTube R2 read; Nov 30 07:45 run — EXP-022 TikTok R3.

- 2026-11-29 ~19:45–20:05 UTC — Loop run (19:45): Dailymotion local discrimination test retried + 13:45 results folded into the record. Step: complete the unfinished discrimination test (cloud-browser-only vs everywhere). My first launch failed on the missing PLAYWRIGHT_BROWSERS_PATH (runbook requirement); retried with it set. RESULT: INCONCLUSIVE as a playback test, failure mode pinned down (evidence dailymotion-local-test-2026-11-29/check3.log + diag.json + check-diag.log; scripts check_dailymotion_local.py + check_dailymotion_diag.py): (1) curl through the SAME relay proxy fetched https://www.dailymotion.com/video/xc0z282 in 1.18 s (HTTP 200, 192,410 bytes) — Dailymotion IS reachable from the local egress. (2) Local Chromium (fresh context, same relay) timed out at 90 s on page.goto(domcontentloaded) — 3rd consecutive timeout. (3) Diagnostic: example.com loads in the same browser in 1.5 s; the Dailymotion page's navigation COMMITS in 1.2 s but document.readyState stays "loading" with outerHTML frozen at exactly 148,135 bytes and body text 0 for 60+ s — the document stream stalls mid-transfer, player never initializes. The local browser CANNOT test Dailymotion playback at all; the discrimination question stays UNANSWERED by this route; the stall is an environment limitation, not evidence about Dailymotion's service — do NOT report it to support as a Dailymotion fault. What stands: the cloud-browser evidence (all three test videos + the unrelated xc0z282 control fail identically there). Gmail reply draft r8869964063357865657 predates the 13:45 re-test — it needs the 6 fresh Report IDs + the xc0z282 control finding added BEFORE sending; do NOT send the stale draft as-is; sending needs Mohamed's explicit approval (evening message ~17:34 UTC, no reply yet); no Gmail write made this run. STATE.md (items 27 DONE, 28 CURRENT + dated entries + pending-push note), RUNLOG.md (13:45 + this line), EXPERIMENT_LOG.md (EXP-019 YouTube publish + Dailymotion morning/13:45/local-test entries) updated. No push (loop rule; last pushed 8fa1863f). Next: Nov 30 01:45 run — EXP-021 TikTok R3 (Branch B re-test, +24 h) + EXP-022 YouTube Short R2 read (x7JsQ9d26GU); Nov 30 07:45 run — EXP-022 TikTok R3.

- 2026-11-30 ~02:00 UTC — Loop run (01:45): EXP-021 TikTok R3 (Branch B re-test) + EXP-022 YouTube R2 read. Step 0 (ledger first): no gaps on any working platform — EXP-019..023 ✓ on TikTok/YouTube/Facebook; Instagram + Dailymotion BLOCKED. (1) TikTok R3 (cloud browser task 4473e8ad, 01:47–01:59 UTC, read-only): EXP-021 LIVE, Public, 0 views / 1 like / 0 comments, caption exact, AI label on; Analytics last 7 days — views 15, profile views 41, likes 8, comments 3, shares 1, $0.00; Personal profile 100%, For You 0%, Search 0%. VERDICT: the Branch B re-test FAILS — still 0% For You at +24 h (honest scope: not the tree's clean re-test — the 72 h pause was rejected by Mohamed and EXP-021 published early from the local browser via Playwright, same automation; the session discriminator is EXP-023, R3 Dec 1). NEW, UNCONFIRMED: profile header now shows 7 followers (was 0 at every prior read) — needs confirmation next read. EXP-023 Public, 0/0/0, "Content under review" notice gone. Account type (Creator/Business) NOT stated in Settings — open, not blocking. No slider challenge, no login redirect. (2) YouTube R2: EXP-022 Short x7JsQ9d26GU, 17 views, 0.3 h watch time, viewed 38.5% / swiped 61.5% (EXP-021 was 46.9% viewed at R2 — upgrades did not lift the viewed rate at this early read; retention not ready, no verdict), Shorts feed 94.1%, search 5.9%, 0/0/0; avg view duration shown as 3:00 for a 1:51 video — impossible, recorded not used. EXP-023 Short LuXj-66jjcE: 5 views, viewed 100%. Channel: 1 sub, 57 views / 3.0 h last 28 days. (3) Voice-performance research read (research/voice-performance-2026-11-30.md); script-level levers (§6A) apply in EXP-024's production. EXPERIMENT_LOG.md (EXP-021 R3 + EXP-022 YouTube R2 + new EXP-023 section), STATE.md (item 29 DONE, item 30 CURRENT + dated entry + pending-push note) updated. No push (loop rule; last pushed 8fa1863f). Next: Nov 30 07:45 run — EXP-022 TikTok R3 + produce + publish EXP-024 (riddle round 6, voice levers applied, video #2 of today's 3/day); Dec 1 01:45 run — EXP-023 TikTok R3.
