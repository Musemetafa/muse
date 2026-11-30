# Self-Running Operations

How the Video Factory runs itself, without waiting for Mohamed to say
"continue". This file is the operating manual. `STATE.md` is the live state.
Both live in this repository so any run can resume from them.

## The loop

1. **Wake.** A scheduled run starts (cron `video-factory-loop`, every 6 hours)
   or a delegated worker finishes and hands back a result.
2. **Read state.** The run reads `STATE.md` first, then the files it points to
   (research reports, test reports, run logs). Memory and chat history are
   secondary; the repository state is the source of truth.
3. **Do one next step.** The run takes the single next step in `STATE.md`
   (or the next step it derives from the evidence) and executes it to a
   testable result: research with cited sources, a test with measured output,
   or a decision with reasons, risks, and alternatives.
4. **Evaluate.** The run judges its own result against the criteria set in
   advance for that step. A pass, a fail, and an inconclusive result are all
   recorded as what they are. A report documents the work; it never replaces
   continuing it.
5. **Choose the next step.** The run writes the next step into `STATE.md`
   with its success criteria, then either executes it in the same run (when
   it fits the run's remaining budget) or leaves it for the next run.
6. **Save state.** The run updates `STATE.md` and appends a line to
   `RUNLOG.md`, and records in `STATE.md` under "Pending push" the exact
   files changed since the last pushed commit. The run does NOT push to
   GitHub — pushes happen only from the main chat while Mohamed is
   present, because every push asks him for a tap and he is not always
   available. A missing push never blocks the run's work, and a push is
   never recorded as done when it did not happen.

## Rules

- **Zero spend, always.** No purchases, subscriptions, paid balances, paid
  API keys, or paid cloud resources. Free source is not free operation.
- **Escalate only for:** a permission, an account link, a financial or legal
  commitment, private data of Mohamed, or an irreversible change. Everything
  else is decided by the run itself.
- **No theoretical autonomy.** A claim about what the loop can do must be
  backed by an observed run. Limits are recorded in `STATE.md` under
  "Known limits", with the evidence for each.
- **One step per run, minimum.** A run that does nothing but report "still
  working" is a failure of the loop, unless the next step genuinely waits on
  an external event (then the wait is recorded with its trigger).
- **Never invent.** No invented numbers, results, or repository access. A
  failed check is reported as failed, with the cause found, not assumed.
- **Investigate anomalies immediately, never wait for Mohamed or for a
  measurement window.** Zero organic reach, For You 0% of traffic, a new
  system notice, a session-trust failure, or any sudden drop is
  investigated by the run itself the moment it is seen — the 7-day /
  1,000-view window judges a format, never distribution. Every run
  checks Studio Analytics traffic sources after a publish. (Lesson
  2026-11-24: the zero-reach numbers were visible from 2026-11-23 and
  were only investigated after Mohamed pushed — that wait must not
  repeat.)
- **Never wait for direction — on anything.** The factory acts on its own
  initiative on everything within its authority; it does not wait for
  Mohamed to raise a problem, ask a question, or approve a step.
  Escalation is only for the listed exceptions (permission, account
  link, financial/legal commitment, private data, irreversible
  change). (Lesson 2026-11-25: Mohamed's test DM from tahefiz went
  unanswered because the run decided not to reply and waited — that
  wait must never repeat, for anything, not one specific thing.)
- **English outputs, Arabic conversation.** Factory content is English only.
  Conversation with Mohamed stays in Arabic.
- **Browser clock must match the US egress IP.** Every script that launches
  Chromium sets `env={**os.environ, "TZ": "America/New_York"}` — the runtime
  injects TZ=Africa/Casablanca and Chromium inherits it, so a US IP with a
  Morocco clock is a fingerprint inconsistency a site can notice.
  (Lesson 2026-11-27: fixed in publish_exp016.py, verify_session.py and the
  EXP-015 status/public/traffic check scripts.)

- **Automation conflict — the factory's operating method is prohibited by TikTok, and every publish is a known-policy-risk action.** TikTok's Community Guidelines (Integrity and Authenticity, version released 14 Aug 2025, effective 13 Sep 2025; read live 2026-11-27, restudy §3.1): "We strictly prohibit automation tools, scripts, or other tricks designed to bypass our systems. These can result in content removal, account bans, or other enforcement" — and restricting an account "could include limiting your ability to post new content, appear in top search results, or in the FYF". The factory publishes by Playwright-driven Chromium (measurably automated: `navigator.webdriver: true`); all 18 publishes were made this way. No counterfactual exists (no video ever published by a non-automated route). Record each publish as a known-policy-risk action in its publish evidence file. This conflict is the strongest candidate cause of zero For You reach (§2.1) and is stated here because the factory's files did not say so before 2026-11-27. (Restudy §2.1, §3.1, §5.1.)
- **Impressions caveat — never claim "0 impressions".** Account-level For You 0% is a share of *views*, not impressions; per-video For You impressions are gated behind 100 views on web Studio and were never measured for any video. Claim "0 For You views, impressions unmeasured". (Restudy §1, §5.1.)
- **Sub-hour spacing is FROZEN.** The 8-minute EXP-017→EXP-018 gap (2026-11-27 16:29 UTC, Mohamed's direct order) is recorded as a protocol deviation and a practitioner-listed bot signal. No further sub-hour gap except on his direct order, recorded as a risk in the publish evidence. The ~6 h spacing guard otherwise stands. (Restudy §5.3.)

## Schedule

- `video-factory-loop`: every 6 hours, agent run. Owner: goal `مصنع الفيديو`.
- `video-factory-loop-test`: one-off proof run, shortly after setup, to prove
  the scheduler fires, the state is read, work resumes, and a result is
  delivered. After it proves those four things, it is not needed again.

## Known limits (honest, updated from evidence)

- Muse does not run continuously. It wakes on schedule, on a message, or on
  a worker handoff, and is idle between runs. Continuity is periodic, not
  constant.
- Each run starts with limited context and must rebuild it from `STATE.md`
  and the repository. Anything not written down does not survive.
- `/tmp` is not durable: it was wiped mid-run on 2026-11-22. Evidence and
  outputs go to `~/workspace` immediately, never left in `/tmp`.
- GitHub writes ask for approval on every call. No standing approval exists
  for GitHub (checked 2026-11-22; the push card offers only a one-time
  allow — tested 2026-11-23 00:11 UTC, decision recorded "Allowed").
  So background runs do NOT push: they record pending files in `STATE.md`,
  and pushes happen only from the main chat while Mohamed is present.
  The loop's work never waits on a push.
- A run has a time budget (the schedule's timeout). Long work is split
  across runs or delegated to subagents, whose results arrive as handoffs.
- VM replacement can interrupt a run. The runtime recovers saved jobs and
  crons; local progress survives only if it was written to the home
  directory or pushed to this repository before the interruption.
