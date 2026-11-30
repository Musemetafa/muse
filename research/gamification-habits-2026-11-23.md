# Module 4 — Gamification & habit architecture

**Date:** 2026-11-23 · **Domains:** D12 (gamification and habit architecture)
**Status:** DONE as a learning module. **Level after this module: D12 LEARNING — not TESTED.**
No account data exists yet and no video of ours has return, follow, or comment data, so nothing
here is proven about *our* format. This module changes what the factory builds next
(a return-loop design: daily-round ritual, series streak counter, score cards, difficulty
ladder, comment leaderboards), and its claims stay labelled until our own follow, profile-visit,
and returning-commenter data exist.

**How to read the labels:** [OFFICIAL] = TikTok's own pages or publications, or a company's own
filings and help pages. [ACADEMIC] = peer-reviewed or published research with data.
[PRACTITIONER — with data] = a practitioner analysis that shows its numbers, sample and method,
and can be checked. [PRACTITIONER — claim] = advice with no data shown. [UNPROVEN] = a number
or rule with no source the factory could verify. [INFERENCE] = the factory's own reasoning from
the above, flagged as such. A claim's label is part of the claim.

**The one-sentence version:** a viewer comes back tomorrow not because a counter told them to,
but because the same cue at the same time delivered a reward they could not fully predict —
a question they almost knew, a score they can beat, a streak that is theirs to protect — and
the factory's job is to build that loop out of honest, renderable pieces (a daily ritual, a
visible series day-count, a score to beat, a weekly reset) while refusing the pieces that turn
a ritual into a compulsion (fake personal streaks, catastrophe framing, pay-to-repair, public
shaming of the bottom of a leaderboard). The literature says gamification reliably buys
engagement and only sometimes buys learning, that leaderboards can *reduce* motivation over a
semester, and that the most-quoted Duolingo numbers in the factory's own Scan 1 do not survive
verification — so the return loop is adopted as a set of falsifiable tests, not as a proven
recipe.

---

## 1. What a habit is, and what it is not

### 1.1 The academic definition: repetition in a stable context

[ACADEMIC] Wood & Rünger (2016, *Annual Review of Psychology* 67: 289–314) define habits as
behaviours that form when people pursue goals by repeating the same response in a given
context: the repetition builds context–response associations in memory, and once formed the
habit is triggered by the cue rather than by a decision. Three properties matter for the
factory. First, habits are *context-cued*, not motivation-cued: the trigger is a stable
feature of the situation (a time, a place, a preceding routine), and once the association is
built, intentions and goals become less influential. Second, habits are the *efficient,
default* mode of response — they run with little deliberation. Third, habits and deliberate
goal pursuit guide action synergistically; a habit is not the opposite of a goal, it is a
goal that has been automated. The practical consequence: a return loop cannot be built out
of motivation alone. It needs a stable cue the viewer can attach the behaviour to, repeated
in the same form, until the cue does the work that willpower used to do.

[ACADEMIC] The one real-world measurement of the time course is Lally, van Jaarsveld, Potts
& Wardle (2010, *European Journal of Social Psychology* 40(6): 998–1009). Ninety-six
volunteers chose one eating, drinking, or exercise behaviour and repeated it daily in a
consistent context for 84 days, rating automaticity with the Self-Report Habit Index. For
the 39 participants whose data fitted the model well, the median estimated time to reach
95% of their automaticity plateau was **66 days, range 18 to 254 days**. Two parts of that
finding are usually dropped, and both change the design. First, the range is more than
fourteen-fold: 66 days is a median, not a date on which a habit appears. Second, missing a
single day did **not** materially alter the longer formation curve — a missed day does not
reset the habit. That second finding is directly load-bearing for §7 and §9: a streak that
treats one missed day as a catastrophe contradicts the evidence about how habits actually
form.

[INFERENCE] For the factory, the Lally range sets the horizon. A daily quiz cannot be a
"habit" after a week of posting; the honest claim is that a *ritual* can be recognisable in
a week and a *habit* is a two-month project at the median, with wide individual variation.
Any design that promises habit formation in 21 days is repeating a myth (Maltz, 1960, via
secondary summaries) that Lally's data refutes. The factory's experiment windows (7 days
after publish) can therefore measure *return signals* — follows, profile visits, score
comments — but cannot measure habit formation itself. Do not let a 7-day test claim a
habit result.

### 1.2 Duhigg's habit loop: cue–routine–reward, plus craving

[PRACTITIONER — claim] Charles Duhigg (*The Power of Habit*, 2012) popularised the habit
loop as three steps — **cue, routine, reward** — with a fourth element, **craving**, as the
engine: over time the cue and the reward become intertwined until anticipation of the reward
drives the routine automatically. Duhigg is a journalist synthesising MIT basal-ganglia
research (notably Ann Graybiel's work on chunking), not a peer-reviewed source, so the loop
is used here as a design vocabulary, not as evidence. Its value is structural: it forces
three design questions the factory must answer for every return mechanic — *what is the
cue? what is the routine? what is the reward?* — and it names the failure state precisely:
a loop with a cue and a routine but no real reward does not survive, and a loop whose reward
is only the absence of a punishment (not losing the streak) is a loop running on fear, not
on craving. That distinction returns in §8.

### 1.3 What the factory cannot do: track a viewer

[INFERENCE] Every habit model above assumes a *person* whose repetitions can be observed.
The factory has no such person. TikTok Studio gives aggregate retention curves, follower
counts, profile visits, and comment totals — it does not give per-viewer return histories,
and the factory will not attempt to build per-viewer tracking (it has no lawful or technical
route to it, and the factory's standing boundaries forbid collecting private data). This is
the single largest structural fact of the return loop, and it shapes everything in §9:

- The factory can render a **series** streak ("Day 14 of the daily quiz") but cannot render
  a **viewer** streak. Any on-screen counter that implies "your streak is 14 days" would be
  a fabrication. The counter must be the series', and the viewer's streak must live where
  the viewer keeps it: in their head, and in their comments.
- Return must be measured by **proxies**, not by observation: follows per view, profile
  visits per view, the share of comments that report a score, and — by manual sampling —
  repeat commenters. None of these is a habit measure. All of them are return *signals*.
- The loop therefore has to work **without enforcement**. Duolingo can withhold a flame;
  the factory cannot withhold anything. Its only levers are the video itself, the caption,
  and the comment thread. A return loop that only works when the platform enforces it is
  not a design the factory can build.

---

## 2. Four models, and what each predicts for a daily quiz

### 2.1 Fogg's Behaviour Model: B = MAP

[PRACTITIONER — claim] BJ Fogg's Behaviour Model (first published 2009, Persuasive
Technology conference; expanded in *Tiny Habits*, 2019) states that a behaviour happens when
**Motivation, Ability, and a Prompt converge at the same moment: B = MAP**. If any element
is missing or insufficient, the behaviour does not occur. Fogg's central design claim is
that increasing Ability (making the behaviour easier) is almost always more effective and
more sustainable than trying to increase Motivation. Motivation has three core pairs
(sensation: pleasure/pain; anticipation: hope/fear; belonging: social acceptance/rejection).
Ability is simplicity, decomposed into time, money, physical effort, mental effort, social
deviance, and non-routine. Prompts come in three kinds, matched to the viewer's position:
a **Spark** (high ability, low motivation — the prompt itself must motivate), a
**Facilitator** (high motivation, low ability — the prompt must make it easier), and a
**Signal** (both sufficient — a plain reminder).

[INFERENCE] Fogg is the most directly actionable of the four models for a feed product,
because it tells the factory where to spend effort. The target behaviour — "open TikTok,
find @TheQuizTeaser, watch today's round, comment your score" — is high-friction as a
*deliberate* act and low-friction as a *feed* act: the viewer does not search for the
account, the algorithm brings the video to them. That means the factory's real prompt is
not a notification it controls (it has none) but the video appearing in the feed at a
consistent time — a Signal prompt, which only works if motivation and ability are already
sufficient. Three Fogg predictions follow, each testable:

1. **Ability first.** The return behaviour must be *tiny*: one video, one round, one
   comment ("7/10"). Anything that asks the viewer to do more — visit a profile, find a
   playlist, remember a score from yesterday — raises the ability threshold and kills the
   behaviour before motivation matters. The score must be reportable in the comment box
   in under five seconds.
2. **The prompt is the schedule.** A daily video at a consistent time *is* the prompt,
   and inconsistency is not a neutral omission — it removes the prompt entirely. A missed
   day does not just lose a day's views; it breaks the cue the loop depends on.
3. **Motivation is the unreliable lever.** Fogg's own warning is that motivation is the
   least reliable element to design around. A return loop built on "make them *want* it
   more" (bigger prizes, louder hype) is building on the weakest leg. Build on ability
   (make returning effortless) and prompt (make the cue stable) instead.

### 2.2 Eyal's Hook Model: trigger–action–variable reward–investment

[PRACTITIONER — claim] Nir Eyal (*Hooked: How to Build Habit-Forming Products*, 2014)
describes a four-phase loop — **trigger, action, variable reward, investment** — repeated
until the behaviour moves from externally prompted to internally triggered. External
triggers (a notification, a post in the feed) give way to internal triggers (an emotion or
routine: boredom, the end of lunch, "it's quiz time"). The action is the simplest behaviour
done in anticipation of a reward. The reward must be **variable** — the user cannot fully
predict what they will get — and Eyal groups variable rewards into three kinds: **of the
tribe** (social validation, belonging), **of the hunt** (information, resources, things
sought), and **of the self** (mastery, competence, completion). The investment is
something the user puts in that improves the next pass and stores value: content created,
followers accrued, skill acquired, a streak built. Eyal's own test of whether the loop is
being used well is the **Manipulation Matrix** (§8): would the maker use the product
themselves, and does it materially improve users' lives?

[INFERENCE] The Hook Model maps onto the factory's format more neatly than any other model
in this module — and that neatness is itself a warning, because the model was built to
describe products that *own* their surface (an app with notifications and accounts). The
factory owns none of that. Mapping it honestly:

| Hook phase | What it is in an app | What it can be for @TheQuizTeaser | What it cannot be |
|---|---|---|---|
| External trigger | Push notification | The video appearing in the feed at a consistent time; the caption; a comment reply | A notification the factory controls |
| Internal trigger | Boredom, loneliness, routine | "It's quiz o'clock" — a time-anchored routine; the itch of an unanswered question from yesterday | A feeling the factory can manufacture on demand |
| Action | One tap | Watching the round; commenting a score | Anything requiring an account action |
| Variable reward | Unpredictable content | The questions themselves (new every day); the score; a surprise "boss question"; a returning question the viewer now gets right | A prize, a payout, a personalised outcome |
| Investment | Data, content, followers | The viewer's own score history in comments; their growing knowledge (returning questions answered correctly); the series day-count they have followed | A stored streak, a profile, an asset the factory holds |

Two predictions follow. First, the **variable reward is already built into the format**:
a quiz question is a reward of the hunt (information sought) and of the self (mastery —
"I knew that one"), and its variability is free, because the questions change daily. The
factory does not need to add variable rewards; it needs to avoid *removing* the variability
it already has (see §4.3 on why a fixed, predictable round structure kills the hunt).
Second, the **investment phase is the weak link**: in an app, investment is stored value
(the profile, the streak, the data). On TikTok the factory stores nothing for the viewer,
so investment must be *felt* rather than stored — the viewer invests attention and memory,
and the payoff is visible competence ("I got the returning question right this time").
That is a thinner investment than Duolingo's, and the factory should expect a thinner
habit for it. Do not design as if the investment were as strong as an app's.

### 2.3 Self-Determination Theory: autonomy, competence, relatedness

[ACADEMIC] Self-Determination Theory (SDT), developed by Edward Deci and Richard Ryan
(1985 book; Ryan & Deci, 2000, *American Psychologist*), holds that humans have three
innate psychological needs — **autonomy** (experiencing oneself as the origin of one's
actions), **competence** (feeling effective, growing in mastery), and **relatedness**
(feeling connected to others) — and that satisfying all three predicts intrinsic motivation
and well-being. The theory replaces the intrinsic/extrinsic binary with a continuum: extrinsic
motivation ranges from fully controlled (done only for a reward or to avoid punishment) to
fully internalised (done because the person has made its value their own). Its most
practically important finding for this module is the **overjustification effect**: introducing
tangible, expected, contingent rewards for an activity people already find interesting can
*reduce* their later intrinsic motivation. [ACADEMIC] Deci, Koestner & Ryan (1999)
meta-analysed 128 studies and found that tangible, expected, contingent rewards reliably
undermined intrinsic motivation for interesting tasks. The mechanism is perceived locus of
causality: the reward shifts the reason for acting from internal enjoyment to external
payment, and when the reward stops mattering, so does the activity.

[INFERENCE] SDT is the model that most constrains the factory, because it predicts the
exact failure the other models invite. A quiz is intrinsically interesting to the people
who like quizzes — the curiosity gap (M3) is its own reward. Layering a heavy extrinsic
system on top (points for everything, badges for attendance, a leaderboard that ranks
everyone) risks shifting the locus of causality outward: the viewer stops watching because
the questions are interesting and starts watching because the streak demands it, and then
the day the streak breaks, there is nothing left. SDT's three needs translate into three
design tests for every mechanic the factory adopts:

- **Autonomy:** does the mechanic give the viewer a choice, or does it control them?
  A difficulty ladder the viewer can *choose* ("try the hard round") supports autonomy;
  a streak that punishes a missed day undermines it. A score the viewer reports
  voluntarily supports autonomy; a score the factory assigns and displays does not exist
  as an option anyway (§1.3).
- **Competence:** does the mechanic make the viewer feel *more* capable, or does it
  rank them against people they cannot catch? A personal best ("beat your 7/10")
  supports competence; a global leaderboard supports it only for the top few (§7.3).
- **Relatedness:** does the mechanic connect the viewer to other people, or isolate
  them in a private grind? Comment-based score-sharing and weekly shout-outs support
  relatedness; a solitary streak counter does not.

[ACADEMIC] A 2025 meta-analysis (Kurnaz, *Psychology in the Schools*, 2025; DOI
10.1002/pits.70056 — abstract and secondary summary read, full text not read) found that
gamification's effect on motivation in K-12 settings was significant but **greater for
extrinsic than for intrinsic motivation**, and interpreted this as gamification
implementations functioning primarily as extrinsic motivators — points, badges, leaderboards
— that produce more controlled forms of motivation unless the system is also designed to
support genuine psychological needs. That is the empirical version of the SDT warning:
the default outcome of adding game elements is a viewer motivated *by the elements*, not
by the quiz. The factory's design must therefore earn its intrinsic keep separately, and
the extrinsic layer must be kept light enough not to displace it.

### 2.4 The four models disagree — and the disagreement is the design brief

[INFERENCE] The models do not agree with each other, and pretending they do would hide
the real choices:

- **Fogg** says make it easy and prompt it; motivation is unreliable. **Eyal** says
  build the loop around a variable reward and an investment that stores value. **SDT**
  says beware the reward: it can crowd out the very interest that brought the viewer.
  **Wood & Rünger** say the cue, not the reward, is what eventually runs the behaviour —
  and the cue needs a stable context repeated for weeks.
- The synthesis the factory adopts: **cue stability first** (same time, same structure,
  same opening — the cheapest and most evidence-backed lever), **ability second** (one
  tap, one comment), **variable reward third** (the questions themselves, kept genuinely
  variable), **extrinsic mechanics last and lightest** (a series day-count and a personal
  score, not a badge economy), and **SDT as the veto** (any mechanic that fails the
  autonomy/competence/relatedness test is dropped even if it would raise short-term
  return signals). The veto matters because the other three models will always argue for
  more mechanics; SDT is the only one that argues for fewer.

---

## 3. Loss aversion and the streak as an asset

### 3.1 The theory: losses loom larger than gains

[ACADEMIC] Loss aversion was proposed by Kahneman & Tversky (1979, *Econometrica* 47(2):
263–291) as a component of prospect theory: the response to losses is stronger than the
response to corresponding gains, with losses typically treated as roughly twice as powerful
as equivalent gains. The reference point matters: outcomes are judged against what a
person already has, so something already owned (a streak, a score, a rank) is valued more
highly than the same thing not yet gained. Tversky & Kahneman (1991) extended the idea to
riskless choice — the endowment effect and status-quo bias — which is the form relevant
here: a viewer who *has* a 30-day streak experiences a missed day as a loss of something
owned, not merely as the absence of a gain.

[INFERENCE] Applied to a quiz format, loss aversion is the entire engine of the streak
mechanic, and it has a specific shape the factory must respect. The streak works because
it converts an abstract intention ("watch quizzes") into a concrete, visible asset ("Day
14") that can be *lost*. Three consequences follow. First, the asset must be *visible*
and *counted in public* — a streak nobody can see is not an asset. The factory renders
the series day-count on screen for exactly this reason. Second, the asset's value grows
with its length, so the motivational force of a streak is weakest at the start (Day 2
costs almost nothing to lose) and strongest late (Day 60 costs a great deal) — which means
streaks cannot solve the cold-start problem: they retain people who already have them and
do almost nothing for people who do not. Third, and most important, loss aversion is
*symmetric in its danger*: the same force that brings a viewer back on Day 14 is the
force that makes them quit forever on the day the streak breaks. A broken long streak is
experienced as a real loss, and the rational response to a realised loss is often to stop
playing rather than to start over at zero. This is why Duolingo built streak *protection*
(§6.3) and why the factory's design must include a reset valve (§9.8) from day one, not
as a fix after the first break.

### 3.2 What a streak is, psychologically

[INFERENCE] A streak is not one mechanism but three, and they fail differently:

1. **A commitment device.** The counter makes a vague intention concrete and checkable.
   It works by making the cost of skipping visible *before* the skip. Failure mode: it
   works only while the viewer endorses the commitment; the moment the streak feels
   imposed rather than chosen, it becomes a burden (SDT autonomy violation, §2.3).
2. **An identity statement.** "I am a person who does the daily quiz" is a self-image
   the streak certifies. This is the durable part — identity survives a missed day better
   than a counter does — and it is also the part the factory can least control, because
   identity is built by the viewer, not rendered by the factory.
3. **A loss to be avoided.** The counter as an asset (§3.1). This is the powerful part
   and the dangerous part: it motivates by fear of loss, and fear is the motivation Fogg
   lists as least reliable and SDT lists as most controlling.

The factory's design rule, derived from this split: **build the streak as a commitment
device and an identity statement, and treat the loss-avoidance component as a side effect
to be managed, not as the engine to be maximised.** In practice that means celebrating
the count, never threatening its loss; framing a missed day as a pause, not a failure;
and making the restart cheaper than the quit (§9.8).

### 3.3 The cold-start problem streaks cannot solve

[INFERENCE] A streak mechanic has no power over a viewer who has no streak. The first
two weeks of a daily series — exactly the period the factory is in now, with 0 followers
and 0 videos at diagnosis — are the period when streaks contribute nothing, because there
is nothing to lose yet. What brings a viewer back in week one is not loss aversion but
the other three models: a stable cue (Fogg's prompt), a variable reward they want more of
(Eyal's hunt), and a question that was genuinely interesting (SDT's intrinsic motivation).
Any return-loop design that leans on streaks in week one is leaning on a mechanism that
has not switched on yet. The factory should therefore sequence its mechanics: **weeks 1–2,
the ritual and the questions do the work; the streak becomes load-bearing only once a
visible day-count exists that a viewer could feel attached to.** Do not judge the streak
mechanic by week-one data, and do not judge the ritual by week-eight data.

---

## 4. Variable rewards: what varies, what must not

### 4.1 The schedule: variable ratio is the most extinction-resistant

[ACADEMIC] Ferster & Skinner (1957, *Schedules of Reinforcement*) established that
reinforcement schedules determine response rate and resistance to extinction. In a
**variable-ratio** schedule, reinforcement arrives after an unpredictable number of
responses; it produces high, steady response rates and is the most resistant to extinction
of the four partial schedules — more so than fixed-ratio, fixed-interval, or
variable-interval schedules. The textbook example is the slot machine: the player cannot
predict which pull pays out, so every pull might be the one, and stopping would mean
possibly missing the next reward. The mechanism is uncertainty itself: when reward is
predictable, the organism learns when not to bother; when it is unpredictable, every
response carries the possibility of payoff.

[INFERENCE] The factory must be precise about what this does and does not license. The
variable-ratio finding is about *response persistence under uncertainty*, demonstrated in
animals and generalised to gambling. It is not a finding that "unpredictability is good
for learning" or that "variable rewards make good content". Its legitimate application to
the factory is narrow: **the questions themselves are the variable reward, and their
variability is what keeps the viewer pulling the lever.** A viewer who knows exactly what
kind of question comes next, in what order, at what difficulty, has a fixed schedule —
and a fixed schedule teaches the viewer exactly when to stop paying attention. The
illegitimate application — and the one the factory must refuse — is to make the *reward
itself* a gamble: randomised prizes, loot-box-style bonuses, "maybe you'll win something".
That is a slot machine with no learning attached, and it crosses the line drawn in §8.

### 4.2 Eyal's three kinds of variable reward, mapped to a quiz

[PRACTITIONER — claim] Eyal groups variable rewards into rewards **of the tribe** (social:
validation, belonging, being seen), **of the hunt** (material/informational: things sought
and found), and **of the self** (mastery: competence, completion, control). The factory's
format contains all three already, in different strengths:

- **Hunt (strongest).** The answer to a question the viewer almost knew. This is the
  core reward of the format and the one M3 already analysed: the curiosity gap closes,
  the answer is surprising or satisfying, and the viewer has *found* something. It is
  variable because the questions change daily and the viewer's own knowledge varies.
- **Self (strong).** The score, and the improvement in it. "I got 8/10 today, 6/10
  yesterday" is a mastery reward that compounds across days — and it is the only one of
  the three that is entirely within the viewer's control, which is why it is the safest
  to emphasise (SDT competence, §2.3).
- **Tribe (weakest, and the one to build).** Social validation for a good score, being
  seen in the comments, a weekly shout-out. The factory currently has almost no tribe
  reward: there is no community yet, and the comment thread is the only place it can
  grow. This is D15 territory (community), not D12, and M4 must not pretend the tribe
  reward exists before it does. A leaderboard with three commenters is not a tribe; it
  is an empty room with a ranking in it.

[INFERENCE] The design implication is to **spend the variable-reward budget on the hunt
and the self, and to treat the tribe as a slow build, not a launch feature.** Concretely:
vary the *questions* (topics, difficulty, the "boss question"), vary the *score
challenge* ("beat your yesterday"), and keep the *structure* fixed (same opening, same
round shape, same closing). Vary the content, never the ritual. The ritual is the cue
(§1.1); varying it destroys the cue.

### 4.3 What must not vary: the ritual, the fairness, the difficulty contract

[INFERENCE] Variability has a boundary, and crossing it is a failure mode, not a feature.
Three things must stay fixed, or the variable reward stops being a reward and becomes
noise:

1. **The ritual structure.** Same opening line, same round shape, same closing, same
   posting time. Wood & Rünger (§1.1) require a stable context for a cue to form; a
   format that reinvents itself daily has no cue.
2. **The fairness of the score.** A score must mean the same thing every day: same
   number of questions, same difficulty mix, same scoring. If Tuesday's 8/10 is easier
   than Monday's 6/10, the score stops being a mastery signal and becomes a lottery
   ticket — and a lottery ticket is not a competence reward, it is a variable-ratio
   schedule pointed at the wrong thing.
3. **The difficulty contract.** M3 established the inverted-U: questions must be almost
   knowable. A day that is all trivial questions and a day that is all impossible
   questions both break the contract, and the viewer learns that the score does not
   reflect them. The difficulty ladder (§9.5) varies difficulty *across the week in a
   stated pattern*, not randomly within a day.

---

## 5. What gamification actually does: the meta-analytic record

### 5.1 The headline: small-to-moderate gains, mostly on engagement

[ACADEMIC] Sailer & Homner (2020, *Educational Psychology Review*) meta-analysed
gamification's learning outcomes and found significant **small** effects: cognitive
outcomes g = 0.49, motivational outcomes g = 0.36, behavioural outcomes g = 0.25 — with
the motivational and behavioural effects less stable under high methodological rigour than
the cognitive effect. Game fiction and social interaction were significant moderators of
behavioural outcomes, and combining competition with collaboration was particularly
effective. [ACADEMIC] Ritzhaupt et al. (2021) found moderate-to-large effects on affective
outcomes (g = 0.574) and behavioural outcomes (g = 0.740) — larger numbers, same direction.
The honest reading across both: gamification reliably moves engagement and affect, moves
learning less, and moves it least when the studies are most rigorous.

[ACADEMIC] The most directly relevant meta-analysis for this factory is Özdemir (2025,
*Journal of Computer Assisted Learning* 41(1), e13084) — the "2025 meta-analysis on
game-based quiz formats" cited in Scan 1 (C2), now verified. It pooled **43 studies,
3,353 students** (1,706 experimental, 1,647 control) on Kahoot!, a game-based quiz
platform, and found a significant moderate positive effect on academic achievement
(**effect size 0.772**, 95% CI 0.540–1.004), a very large positive effect on retention
(**1.492**), a large positive effect on motivation (**0.960**), a small negative effect on
anxiety (**−0.338**, i.e. a moderate reduction in anxiety), and a medium positive effect
on attitude (**0.678**). These are the largest numbers in this module — and the ones that
need the most care. Kahoot! is a *classroom* quiz game: a teacher runs it, students play
together in real time, and the game is embedded in a lesson with a teacher who can act on
the results. A TikTok quiz video is none of those things: no teacher, no synchronous
group, no lesson around it, no control over who watches or for how long. The transfer
from Kahoot! to TikTok is an [INFERENCE], not a finding, and the retention effect size
(1.492) is the least transferable number in the set, because Kahoot!'s retention is
measured as test retention in a classroom, not as a viewer returning to a feed tomorrow.
Use Özdemir as evidence that *game-based quiz formats can work powerfully in classrooms*,
and as a hypothesis — not a promise — for short-form video.

### 5.2 The qualifier: the gains are mostly extrinsic

[ACADEMIC] Kurnaz (2025, *Psychology in the Schools*; DOI 10.1002/pits.70056) — see §2.3.
[ACADEMIC] A 2026 systematic review in *Frontiers in Education* (gamification and
self-regulated learning in digital environments, 44 empirical studies 2020–2025, DOI
10.3389/feduc.2026.1939666) found an *enabling* configuration — adaptive challenge,
meaningful learner choice, immediate goal-referenced feedback, teacher facilitation — and
an *undermining* configuration — **sustained competition, reward salience, and limited
personalisation** — plus an explicit "dark-side pathway" in its model. That is the
peer-reviewed version of this module's central warning: the same elements that raise
engagement (competition, salient rewards) are the ones that undermine self-regulation when
they are sustained and unpersonalised. The factory's leaderboard and streak designs must
be read against that sentence, not around it.

### 5.3 What the meta-analyses do not cover

[INFERENCE] No meta-analysis in this module studies short-form video, TikTok, or any
feed-based quiz. No study measures "return tomorrow" as an outcome for a video format;
the outcomes are classroom achievement, motivation scales, and retention tests. The
factory is therefore extrapolating from classrooms to feeds on every claim in this
section, and the extrapolation has a known weak point: in a classroom the audience is
captive and the teacher supplies the cue, the prompt, and the social context. On TikTok
the audience is one swipe from leaving and the factory supplies none of those things.
The meta-analytic numbers are the best available prior; they are not a forecast.

---

## 6. The Duolingo case: what is verified, what is not

### 6.1 The correction Scan 1 needed: there is no "2016 Frontiers in Psychology streak study"

[ACADEMIC] Scan 1 (C2) cited "a 2016 *Frontiers in Psychology* study linking streaks to
higher engagement and retention" and a "2025 meta-analysis in the *Journal of Computer
Assisted Learning* … for game-based quiz formats". The second citation is verified (§5.1:
Özdemir 2025). **The first is not, and the module corrects it.** No paper matching that
description was found in this module's searches. What exists is:

- [ACADEMIC] Huynh, Duy & Iida, Hiroyuki (2017). "An analysis of winning streak's
  effects in language course of 'Duolingo'." *Asia-Pacific Journal of Information
  Technology and Multimedia*, 6(2): 23–29. Using game-refinement theory as an assessment
  method on two user groups, the authors found the winning streak boosted learners'
  motivation and attention to complete their goals, and that the effect was **more
  significant for advanced learners** at high milestones than for beginners at low ones.
  The method is a modelled enjoyment measure (game-refinement values), not a randomised
  trial and not a direct retention measurement; the sample is about 1,000 users of three
  language courses, analysed through the game-refinement lens. It is real evidence, but
  it is weaker evidence than "a study linking streaks to retention" implies.
- Huynh, Zuo & Iida (2016), a conference paper applying the same game-refinement method
  to badges and streaks — the likely origin of the "2016" in Scan 1's citation, misattributed
  to the wrong journal.
- The "34 hours of Duolingo equals one university semester of Spanish" figure, sometimes
  attributed to *Frontiers in Psychology* in secondary summaries, is in fact Vesselinov &
  Grego (2012), a **company-funded report, never peer-reviewed, with no control group**,
  in which 88 analysed participants survived from 556 who started; the headline 34-hour
  figure is a mean (8.1 points/hour) whose median is 3.9 points/hour — about 69 hours at
  the median pace. Do not use it. The stronger Duolingo efficacy evidence is Jiang et al.
  (2021, *Foreign Language Annals* 54(4)): 225 learners who had completed beginner
  courses using only the app, tested with official ACTFL reading and listening tests —
  reading at roughly intermediate-low level, listening markedly weaker, speaking and
  writing not assessed.

The historytools.org page that Scan 1 cited as its source for the streak study asserts "a
2016 study published in Frontiers in Psychology demonstrated Duolingo streaks correlate to
higher user engagement and retention rates" without a resolvable citation. That assertion
is [UNPROVEN] as stated, and the module withdraws Scan 1's version of it. The corrected
claim is: **one 2017 journal paper using a modelled enjoyment measure found streaks more
motivating for advanced than for beginner Duolingo learners.** That is a much smaller
claim, and it is the one the factory will use.

### 6.2 The churn figures: UNVERIFIED — do not repeat them

[UNPROVEN] Scan 1 (C2) reported, via the Guul Games vendor blog, that "monthly churn in
major markets reportedly fell from 47% (2020) to 28% (early 2024) as gamification deepened",
attributed to "SEC filings and StriveCloud". **This module attempted to verify the claim
and could not, and it must not be repeated as fact.** The verification attempt found:

1. **Duolingo does not disclose churn in its SEC filings.** Duolingo's Form 10-K reports
   daily active users, monthly active users, paid subscribers, revenue, and bookings. It
   does not report a monthly churn rate. A churn-benchmark source states this explicitly:
   "Duolingo does not disclose churn in its 10-K, only paid subscriber count"
   (subscriptionindex.com). A figure attributed to "SEC filings" that the filings do not
   contain cannot be verified from those filings.
2. **The only sources for 47% → 28% are vendor blogs.** Guul Games and StriveCloud both
   repeat the figures; neither cites a specific filing, date, or document, and the two
   disagree with each other on the details (Guul: 47% in 2020 to 28% "by early 2024";
   StriveCloud: 47% "in mid-2020" to 37% "by early 2023" to 28% "in Western markets by
   late 2023"). A third vendor source gives a different number entirely (FasterCapital:
   "around 4% per month"). Three mutually inconsistent vendor numbers with no primary
   source is not evidence; it is a rumour with footnotes.
3. **The same sources misstate figures that *can* be checked.** Guul claims Duolingo
   had "40.5 million DAUs (up 51% year-over-year) as of 2025" and attributes DAU growth
   to its gamification analysis. [OFFICIAL] Duolingo's own Q2 2025 shareholder letter
   reports **47.7 million DAUs, up 40% year over year** (34.1M in Q2 2024), 128.3M MAUs
   (+24%), and 10.9M paid subscribers (+37%). The "40.5M, up 51%" figure matches
   Duolingo's *Q4 2024* position, not Q2 2025. A source that misattributes a checkable
   number is not a reliable source for an uncheckable one.
4. **The "1.6% DAU increase from a red-dot notification" claim is likewise unverified.**
   It appears only in the Guul vendor blog, with no cited test, date, or primary source.
   [UNPROVEN]; do not use it.

What *is* verified about Duolingo's scale: [OFFICIAL] Q2 2025 shareholder letter — 47.7M
DAUs (+40% YoY), 128.3M MAUs (+24% YoY), 10.9M paid subscribers (+37% YoY), $252.3M
quarterly revenue (+41% YoY). Duolingo is, on its own reported numbers, a very large
retention success. What is *not* verified is how much of that success is caused by
gamification rather than by content, marketing, network effects, or the AI-driven
curriculum changes of 2025 — and the churn figures that were supposed to isolate the
gamification effect do not survive verification. The factory will cite Duolingo's DAU/MAU
growth as [OFFICIAL] company-reported scale, and will not cite the churn figures at all.

### 6.3 Streak protection: the part Duolingo got right

[OFFICIAL] Duolingo's own help centre ("What is a streak?") and its engineering blog
("Protecting streaks from site issues") describe a streak system built with its own failure
mode in mind. A streak is consecutive days with at least one completed lesson; a missed
day breaks it unless a **Streak Freeze** was equipped in advance (a freeze covers one
missed day, is used automatically, and a user can typically hold two). A broken streak can
sometimes be restored with a **Streak Repair** bought with gems (the in-app currency) or
included monthly for Super subscribers — but only in a short window after the break.
Duolingo's engineering blog is explicit about the design reasoning: "Streaks are a mechanic
designed to encourage daily use… If a learner loses their streak because of something out
of their control… then the learner may feel cheated out of their hard work." The company
built an internal "Big Red Button" system to pause the product, tell learners their streaks
were safe, and repair streaks interrupted by outages — because it had learned that an
unfairly broken streak is a churn event.

[INFERENCE] Three lessons transfer to the factory, and one does not. Transferable: (1) a
streak system needs a *protection valve* designed in from the start, not bolted on after
the first complaints — the freeze is the design, not the patch; (2) the protection must be
*visible and understandable in advance* (a freeze you must equip before the missed day
only works if the user knows it exists); (3) the company treats an unfairly broken streak
as *its* failure, not the user's. Not transferable: Duolingo's repair is a *purchase* —
gems, or a paid subscription. The factory sells nothing, charges nothing, and will not
build a pay-to-repair mechanic even in non-monetary form (no "comment five times to restore
your streak"). The factory's equivalent of the freeze is structural, not transactional:
a weekly reset and an explicit "missed a day, you're still in" framing (§9.8).

### 6.4 The caution at the end of the Duolingo story

[PRACTITIONER — with data] Even Duolingo's growth decelerated. Its own disclosures show
DAU growth moderating through 2025 (49% in Q1, 40% in Q2, 36% in Q3, ~30% in preliminary
Q4, per the company's disclosures as summarised in a 2026 securities-litigation notice),
and a 2026 class action alleges the company misled investors about the sustainability of
that growth and the effect of its monetisation push and AI-driven curriculum changes. The
allegations are unproven and the factory takes no position on them; the *disclosed growth
rates* are the point. Gamification did not make Duolingo's growth permanent, and the
company's own 2025 MAU dip followed its AI-driven curriculum changes — a reminder that
the content underneath the mechanics still matters, and that a gamification layer cannot
compensate for a product change users dislike. The factory's version of this caution: the
questions are the product; the streak is the packaging. If the questions get worse, no
streak will save the account.

---

## 7. Failure modes as first-class content

This section is not a footnote. Each failure mode below is a *predicted* outcome of a
specific mechanic, with a named mechanism and a named detector. A return-loop design that
cannot say how it will detect its own failure modes is not a design; it is a hope.

### 7.1 Streak-protection gaming: speed-running the easy content

[PRACTITIONER — claim] The dev.to analysis of Duolingo's gamification (Pocket Linguist,
2026) names the failure precisely: users motivated to maintain a streak at the cost of
careful engagement will **speed-run an easy lesson** — replaying material they already
know, doing the minimum that counts — which "activates the retention mechanism without
the learning". The streak measures attendance, not learning: it counts whether the user
showed up, and cannot see whether anything was learned, whether the session was three
minutes of tapping words already known, or whether the easiest available content was chosen
deliberately. [ACADEMIC] The Huynh & Iida (2017) finding sharpens this: streaks were *more*
motivating for advanced learners than for beginners — which means the mechanic's power is
concentrated exactly where the user has the most to protect and the most skill at gaming it.

[INFERENCE] For the factory, the analogue is direct and must be designed against from day
one. The factory's "attendance" is watching a video; its "speed-run" is a viewer who
watches without attempting the questions — or, worse, a format that *rewards* not
attempting them. The detectors: a rising completion rate paired with a *falling* score-comment
rate (people watch but stop playing); comments that report scores without any wrong answers
ever mentioned; a growing gap between views and comments. The design countermeasure is
structural: the score must require the attempt (the questions are the content, not a
preamble to it), and the factory must never create a "watch this easy video to keep your
streak" path — there is no easier video, because every day's round has the same difficulty
contract (§4.3). The factory's version of Duolingo's "any lesson counts, even a replay" rule
is a deliberate *refusal*: there is no low-effort way to stay in the loop, because the loop
is one video a day and the video is the same shape every day.

### 7.2 XP optimised for quantity over quality

[PRACTITIONER — claim] The same analysis names the second failure: XP is a measure of
*lessons completed*, not learning quality, so a leaderboard built on XP "optimises for
quantity, which drives the exact speed-running behaviour that reduces learning
effectiveness". The metrics that drive engagement (DAUs, session length, streak
continuation) are partially aligned with learning outcomes but diverge significantly at the
edges — the classic **proxy metric problem**: you measure what is measurable (engagement)
and optimise for it, without measuring what you actually care about (proficiency gains),
and optimising for the proxy pushes you toward the divergent cases.

[INFERENCE] The factory's proxy-metric problem is worse than Duolingo's, because the
factory's measurable outcomes are *all* proxies. TikTok Studio reports views, completion,
likes, comments, shares, follows — none of which is "the viewer learned something" or
"the viewer will return tomorrow". A return loop optimised for the measurable proxies will
drift toward whatever raises views and comments fastest, which is not necessarily what
builds a returning audience. The countermeasures are procedural, not mechanical: (1) the
experiment protocol's win condition already requires comments/view AND completion together
— keep it, and add a third leg for return-loop tests (follows per view, or repeat
commenters); (2) never let a single metric decide a return-loop test; (3) treat a metric
that rises while the score-comment rate falls as a *failure* signal, not a success (§7.1).
The score itself is the factory's least-bad proxy for genuine engagement, because reporting
a score requires having attempted the questions — which is why the score-comment rate is
the return loop's primary metric (§9.10), not views.

### 7.3 Leaderboard disengagement at the bottom

[ACADEMIC] Hanus & Fox (2015, *Computers & Education* 80: 152–161) ran the study the
factory most needs to heed. Two runs of the same university course over a 16-week semester,
one with a leaderboard and badges and one without; students were measured at four points.
Students in the gamified course showed **less motivation, satisfaction, and empowerment
over time** than those in the non-gamified class, and the effect of course type on final
exam scores was mediated by intrinsic motivation — the gamified students were less
motivated and scored lower. The authors' own reading: leaderboards typically highlight a
single winner, and given the easy ability to view others' progress and socially compare, a
leaderboard "may be a form of destructive competition and may lead to negative outcomes".
One study, 71 students, one setting — but it is a *longitudinal* study with a control
group, which is more than most gamification advocacy can show, and its direction is the
opposite of the usual pitch.

[ACADEMIC] Toda, Valle & Isotani (2018, "The Dark Side of Gamification", HEFA 2017)
systematically mapped the negative effects of gamification in education and found four:
loss of performance (the most common), demotivation, lack of effect, and worsened
performance — with the **leaderboard the most cited game element across almost all of the
negative effects**, followed by points and badges. Their conclusion is careful rather than
damning: deploying points/badges/leaderboards "without proper instructional and
motivational design support may lead to those negative effects". The leaderboard is not
proven harmful in all cases; it is proven to be the element most often present when things
go wrong.

[INFERENCE] The factory's leaderboard design must therefore be built *around* the bottom
of the board, not the top. Three rules follow, and they are adopted as rules in §10:

1. **Segment, never rank globally.** Duolingo's leagues work (to the extent they do)
   because they group similarly-active users into weekly cohorts that reset. A single
   all-time leaderboard for a TikTok comment thread would rank a viewer who has watched
   for 60 days against a viewer who arrived yesterday — a competition the newcomer cannot
   win and will rationally abandon. The factory's leaderboard is weekly, opt-in, and
   drawn from that week's commenters only.
2. **Rank the behaviour, not the person.** The board ranks *scores on this week's
   rounds*, not people. A viewer who scores 4/10 is not "4th from bottom"; they are a
   person who got 4/10 this week, and next week's board is a new board. The weekly reset
   is the anti-demotivation device.
3. **Never display a bottom.** No "last place", no public list that ends with the
   lowest score, no naming of low scorers. The shout-out names the top few and the
   *most improved* — improvement is a ranking anyone can top, including someone who
   started at 2/10.

### 7.4 Shallow engagement vs genuine learning: the plateau problem

[PRACTITIONER — claim] The Duolingo analysis names a third failure: gamification drives
engagement most powerfully in early-stage users — rapid progress, fast XP gain, novelty,
low difficulty — and at intermediate levels progress becomes slower and less visible, the
mechanics feel more like obligations than rewards, and retention falls off sharply. The
problem is not gamification per se; it is that Duolingo's gamification was designed for
retention, not for guiding users through the authentic difficulty of higher levels. [ACADEMIC]
This is consistent with the Kurnaz (2025) finding (§2.3) that gamification's gains are
mostly extrinsic: an extrinsic system has a half-life, because the rewards that felt generous
at Day 10 feel like obligations at Day 100, and the underlying activity has not become more
interesting in the meantime.

[INFERENCE] For the factory, the plateau problem has a specific form: a viewer who has
watched 60 daily rounds has seen 60 rounds of the same shape. The novelty that powered
the first two weeks is gone, the score has plateaued (they get 7/10 most days), and the
streak is now a burden rather than a prize. The countermeasure is not more mechanics —
it is the *content* ladder: the difficulty ladder (§9.5) and the returning-question system
(M3) are what make Day 60 different from Day 6. If the factory's only answer to the
plateau is a bigger streak number, it has already lost: a bigger number is not a reason to
stay, it is a reason to feel trapped. The detector for the plateau is a flattening
score-comment rate among long-tenure commenters while views hold steady — the audience is
still watching, but it has stopped playing. That is the signal to change the *questions*,
not the *mechanics*.

### 7.5 The streak-break catastrophe: the failure mode that ends the relationship

[ACADEMIC] Van Essen & van Ouytsel (2023, *Telematics and Informatics Reports*): a study
of 2,483 early adolescents (mean age 13.46) in Dutch-speaking Belgium found that engagement
in Snapchat streaks was associated with problematic smartphone use, and that FOMO,
problematic smartphone use, and social-media self-control were correlated with the number
of people and the number of days adolescents maintained streaks with (weak relationships,
but present). [PRACTITIONER — with data] A March 2026 study by Bits of Freedom (survey of
300 young people aged 13–21, plus 8 interviews) found 86% of respondents actively maintain
Snapstreaks; 51% of those with a streak would feel bad if the other person broke it; 25%
had **paid at least once** to restore a broken streak (€0.99 per streak); 42% would choose
to get rid of the Snapstreak if they could choose; and a third of those with a streak said
it affects their screen time, with extending streaks acting as a trigger to open the app
daily and then be distracted by the rest of it. Hristova et al. (2022), interviewing
Viennese adolescents aged 14–18, found maintaining streaks shaped both *when* teens
communicated and *what* they sent — including messages whose only purpose was preserving
the count.

[INFERENCE] The Snapchat evidence is the closest available analogue to what the factory
would be building, and it is the most sobering material in this module. Three facts
transfer directly: (1) a streak creates a *felt obligation* that survives the enjoyment
that created it — 42% would remove the feature and still maintain it; (2) the streak
drives *empty* behaviour — messages sent only to preserve the count, which for the factory
means views and comments that carry no engagement with the questions; (3) a broken streak
is experienced as a social loss (51% would feel bad), which is why the break is a churn
event rather than a pause. The factory's streak must therefore be designed *as if* the
break were the most important moment in the loop — because for the viewer, it is. That is
§9.8.

---

## 8. The ethics line: ritual vs compulsion loop

### 8.1 Eyal's Manipulation Matrix, applied honestly

[PRACTITIONER — claim] Eyal's Manipulation Matrix asks two questions: **does the product
materially improve users' lives, and would the maker use it themselves?** Four quadrants:
**Facilitator** (yes/yes — build here), **Peddler** (improves lives, maker would not use
it), **Entertainer** (maker uses it, does not materially improve lives), **Dealer**
(neither — Eyal's word is exploitation). Eyal's own gloss: "Habits can be good or bad
whereas addictions are always bad," and his advice to companies that see unhealthy use is
to reach out and help the user dial it back. The matrix is not a rigorous ethical system —
it relies on the maker's own judgement, which offers little protection against motivated
reasoning — but it forces the builder to sit in the user's chair.

[INFERENCE] Applied to the factory, the matrix gives an uncomfortable answer that must be
recorded, not smoothed over. Does a daily quiz materially improve a viewer's life? In the
modest sense the factory can defend — it teaches real facts, exercises retrieval (M3),
gives a few minutes of satisfying challenge — yes, weakly. Would the maker use it daily?
The factory's makers are an agent and a non-technical founder; the honest answer is that
the factory would watch its own videos for quality control, not as a daily ritual. That
puts the return loop somewhere between Facilitator and Entertainer, not squarely in the
Facilitator quadrant. The implication is not to stop building, but to *earn* the
Facilitator claim rather than assume it: the loop is only defensible if the questions are
real, the answers are true, the score means something, and the viewer is genuinely better
off for having played — more knowledgeable, not merely more retained. A return loop built
on a quiz that teaches nothing is an Entertainer loop at best and a Dealer loop at worst,
because it extracts attention without returning value. This is why the fact-checking domain
(D9) and the retrieval science (M3) are preconditions for the return loop, not parallel
workstreams: a dishonest or empty quiz with a good streak mechanic is worse than an honest
quiz with no streak at all.

### 8.2 The factory's own boundaries, applied to the loop

The factory's standing content boundaries — no harm, no exploitation of children, no hate,
no deception, no impersonation, no theft — are not about video *content* only. Applied to
the return loop, they rule out specific mechanics, and the rulings are adopted as rules in
§10:

- **No deception.** The series day-count must be the series' real day-count. A viewer's
  score must be the score they report, not a number the factory assigns. No fake
  "you're on a 30-day streak" framing, no inflated leaderboard, no manufactured urgency
  ("only 3 spots left on the leaderboard"). A leaderboard with three commenters is shown
  as three commenters.
- **No exploitation.** No mechanic that extracts value from a viewer's fear of loss
  without returning value: no pay-to-repair (there is nothing to pay with, and there will
  not be), no "comment or lose your place", no countdown pressure, no shaming of low
  scorers or of people who missed a day.
- **No dark patterns.** The loop must not use the patterns regulators and researchers
  name as dark: confirm-shaming ("No, I don't want to be smart"), roach-motel
  designs (easy to join, hard to leave — here, easy to start a streak, impossible to
  end it gracefully), or hidden costs. The weekly reset is the anti-roach-motel device:
  every Monday the board is new, and opting out costs nothing because there is nothing
  to opt out of.

### 8.3 The audience includes minors — what that changes

[OFFICIAL] TikTok's minimum age is 13, and its own teen settings (as published in TikTok's
October 2025 guide for parents, reproduced by the National PTA) give younger teens
stricter defaults: accounts for 13–17 are private by default, under-16s have no direct
messaging and their videos are not eligible for other people's For You feeds, and **all
under-18 accounts have a 60-minute daily screen-time limit by default**, with push
notifications muted overnight (9pm for 13–15, 10pm for 16–17) and guided meditation offered
from 10pm. In the US, under-13s get a separate curated experience. The factory's audience
is the US TikTok audience; a material share of it will be 13–17, and the factory must
design as if minors are watching — because they are.

[INFERENCE] Three design consequences follow from the minor audience, and all three are
adopted as rules in §10:

1. **The 60-minute default is a hard design constraint, not a suggestion.** A return
   loop that asks a teen to spend more of their hour on the factory's videos is a loop
   competing with TikTok's own well-being default. The factory's video is 60–110 seconds;
   one video a day is a small share of an hour. The loop must never ask for more than
   one video a day, and must never frame "watch more of ours" as the goal. Three videos
   a day (the factory's posting cadence) is already three separate return opportunities;
   the loop must not try to chain them into a single session.
2. **Streak pressure lands differently on adolescents.** The Snapchat evidence (§7.5)
   is evidence about *adolescents*, not adults: the felt obligation, the paid restoration,
   the messages sent only to preserve the count. A streak mechanic that is a mild
   commitment device for an adult can be a compulsion for a 14-year-old whose
   self-regulation is still developing and whose social world runs through the same app.
   The factory's anti-catastrophe framing (§9.8) is therefore not a nicety; it is the
   primary child-safety feature of the return loop.
3. **No personal data, no targeting of minors, no direct contact.** The factory cannot
   know who is a minor, so it must design for the most vulnerable plausible viewer. That
   means no mechanic that requires a viewer to identify themselves, no direct-message
   engagement (under-16s cannot receive DMs anyway), and no leaderboard that publishes a
   minor's username without their visible, voluntary participation in the comments — which
   is, by definition, what a comment already is. The comment leaderboard only ever
   reflects what a viewer has already chosen to post publicly.

[OFFICIAL — with data] TikTok itself has adopted streak mechanics: in June 2024 it began
testing Snapchat-like **Streaks** in direct messages — a badge and day-count appears after
three consecutive days of messaging, the streak ends if neither person messages within 24
hours, and TikTok nudges users when a streak is about to end (TechCrunch, 6 June 2024,
confirming TikTok's own confirmation of the test). The platform the factory publishes on
therefore already normalises streaks for the same audience, including minors — which is a
reason for care, not for imitation. The factory cannot out-streak TikTok, and should not
try: its streak is a *series* counter in a video, not a *social* counter in a chat, and
that difference is the point. A series counter has no other person to disappoint, no
hourglass notification, and no paid restoration. Keep it that way.

---

## 9. Factory design inputs: the return-loop design

Everything below is a *design input*, not a proven recipe. Nothing in this section is
proven about our format; each input carries a **falsifier** (evidence that would kill it)
and a **test design** (what to vary in EXP videos, what metric decides). The design is
constrained by §1.3: the factory renders video, captions, and comment threads. It cannot
notify, cannot track a viewer, and cannot store a streak.

### 9.1 The daily-round ritual (the cue)

**Design.** One round a day, same time, same opening line, same round shape, same closing
line. The ritual is the cue: the viewer recognises the video in the first second, before
reading the question. The opening line names the day ("Day 14 — the daily quiz") and the
closing line names tomorrow ("Same time tomorrow — Day 15"). The caption repeats the day
number. The ritual is rendered deterministically: the day-count is a parameter in the
render, incremented daily, and the opening/closing lines are fixed strings in the template.

**Why.** Wood & Rünger (§1.1): habits form on stable context cues. Fogg (§2.1): the prompt
is the schedule, and inconsistency removes the prompt.

**Falsifier.** If, after 14 days of consistent-time posting, the share of views arriving
in the first 6 hours after posting does not rise relative to the inconsistent-schedule
baseline (EXP-001/EXP-002), the cue is not forming and the ritual is not doing the work
claimed for it. (A rising share could also reflect algorithm learning; the comparison must
be against the factory's own inconsistent baseline, not against zero.)

**Test design.** EXP-R1: 14 days at a fixed posting time vs the prior irregular schedule;
deciding metric: share of views in the first 6 hours + follows per view. One variable:
posting time only.

### 9.2 The series streak counter (the visible asset)

**Design.** An on-screen counter, rendered in the safe area, showing the series day-count:
"DAY 14" with a small flame or count motif from the factory's icon library. The counter is
the *series'* count, and the voiceover says so once in the first week ("Day 14 of the
daily quiz"), then stops explaining it. The counter never implies a viewer streak. It is
never accompanied by loss language ("don't break the chain").

**Why.** Loss aversion (§3.1): the asset must be visible to be valued. Duhigg (§1.2): the
cue must be recognisable.

**Falsifier.** If adding the counter (vs the same video without it) does not change
follows per view or score-comment rate over a 7-day window, the counter is decoration, not
an asset — remove it and stop spending render complexity on it.

**Test design.** EXP-R2: A/B the counter on/off across matched rounds; deciding metrics:
follows per view AND score-comment rate (both must move; a rise in follows with a fall in
score-comments is the §7.1 failure, not a win).

### 9.3 The score card (the mastery reward)

**Design.** Every round ends with a score card rendered on screen: "YOUR SCORE: _ /10 —
comment it below". The voiceover invites the viewer to comment their score and to beat
yesterday's. The card is identical in shape every day (same position, same layout, same
wording apart from the number of questions) so that the score means the same thing every
day (§4.3). The factory never states a viewer's score; the viewer reports it.

**Why.** SDT competence (§2.3): a personal score is a mastery reward within the viewer's
control. Eyal's reward of the self (§4.2). The score-comment is also the factory's
least-bad proxy for genuine engagement (§7.2).

**Falsifier.** If the score-comment rate (comments reporting a score, divided by views)
does not exceed the comment rate of the no-score-card baseline videos, the card is not
producing the behaviour it exists for. If the score-comment rate rises while completion
falls, the card is costing more attention than it returns.

**Test design.** EXP-R3: score card on/off; deciding metrics: score-comment rate AND
completion (both must hold or rise). Manual sampling: read 50 score comments and check
whether scores vary plausibly (a flood of identical 10/10s is a gaming signal, §7.1).

### 9.4 Returning questions (the competence loop)

**Design.** Each week's rounds include at least one question repeated from an earlier
video in the series (M3's spaced retrieval), introduced as "You saw this one on Day 6 —
do you still know it?" The returning question is the factory's investment phase: the
viewer who answers it correctly *feels* their own accumulated knowledge, which is the
only stored value the factory can offer (§2.2).

**Why.** M3: retrieval practice is the memory mechanism; a correct answer to a returning
question is a competence reward that compounds (SDT). It is also the anti-plateau device
(§7.4): Day 60 differs from Day 6 because the viewer knows more.

**Falsifier.** If rounds with a returning question do not show a higher score-comment
rate than rounds without one, or if the comments on returning questions show no
recognition ("I remember this one!"), the competence loop is not registering and the
returning question is just a repeated question.

**Test design.** EXP-R4: matched rounds with/without a returning question; deciding
metrics: score-comment rate + qualitative coding of 50 comments for recognition language.
Already partly governed by M3's spaced-retrieval rules; this test measures the *return*
effect, not the memory effect.

### 9.5 The difficulty ladder across the week (the variable hunt)

**Design.** Difficulty rises across the week in a stated pattern: Monday easiest, Friday
hardest ("Final Round Friday"), with the weekend as a mixed review round. The pattern is
announced on screen and in the caption, so the viewer knows what to expect and can choose
their day. The ladder varies difficulty *across the week*, never randomly within a day
(§4.3).

**Why.** Eyal's hunt (§4.2): the questions must stay variable, and a stated ladder gives
the viewer a reason to return on a specific day (Friday is the day to prove yourself).
SDT autonomy: the viewer *chooses* whether to take the hard day. Flow (challenge matched
to skill) is the background theory here, cited as a lens, not as evidence measured for
this format.

**Falsifier.** If Friday rounds do not outperform Monday rounds on completion and
score-comment rate — or if Friday completion *falls* below Monday's by more than the
difficulty increase would predict (viewers abandoning rather than rising to it) — the
ladder is miscalibrated or unwanted, and the week returns to a flat difficulty mix.

**Test design.** EXP-R5: 4 weeks of ladder vs 4 weeks of flat mix (sequential, not
simultaneous, because the ladder is a week-level variable); deciding metrics: completion
by weekday + score-comment rate by weekday. Watch specifically for Friday abandonment.

### 9.6 The weekly comment leaderboard (the tribe reward, built slowly)

**Design.** Once a week, a video (or the caption of the Friday round) names the week's
top scorers *from the comments* — top three scores, plus one "most improved" (a commenter
whose reported score rose most across the week). Only commenters who posted a score are
eligible; nobody is ranked who did not volunteer a score. The board resets every Monday.
No all-time board. No bottom displayed. No naming of low scorers, ever.

**Why.** Eyal's tribe (§4.2) and SDT relatedness (§2.3): being seen matters, but only if
the seeing is safe. Duolingo's leagues (§6.3, §7.3): segmentation and weekly reset are what
keep a leaderboard from becoming a demotivation device.

**Falsifier.** If, after 4 weeks of leaderboards, the score-comment rate among *non*-named
commenters falls, or if repeat commenters disappear (Hanus & Fox's direction, §7.3), the
leaderboard is demotivating the base to reward the top — kill it, and do not re-test the
same design. If the leaderboard has fewer than ~10 score comments a week to draw from, it
is an empty room with a ranking in it (§4.2) — do not launch it until the volume exists.

**Test design.** EXP-R6: leaderboard weeks vs non-leaderboard weeks; deciding metrics:
score-comment rate among non-named commenters AND repeat-commenter count (manual sampling).
Launch gate: 4 consecutive weeks with ≥10 score comments per week before the first board.

### 9.7 The mystery question (the variable reward, kept honest)

**Design.** One question per round is unannounced in topic — the "mystery question" —
drawn from a different category than the round's theme, with no advance warning. It is the
deliberate unpredictability in the format: the viewer cannot predict what it will be, only
that there will be one. It is never a prize, never a gamble, never monetised; the reward
is the question itself and the satisfaction of answering it.

**Why.** Variable-ratio logic (§4.1) applied to *content*, not to payout: unpredictability
of the question keeps the hunt alive. M3's curiosity-gap science: a question from an
unexpected category opens a gap the viewer did not know they had.

**Falsifier.** If rounds with a mystery question do not outperform matched rounds without
one on completion (the viewer staying to the end to see it) — or if comments show
confusion rather than delight ("why was there a geography question in a science round?") —
the mystery question is noise, not a reward, and it goes.

**Test design.** EXP-R7: mystery question on/off; deciding metric: completion, with
qualitative coding of 50 comments for confusion vs delight language.

### 9.8 The reset valve: what happens when the streak breaks

**Design.** Two structural valves, built in from day one, not added after the first
complaint. (1) **The weekly reset:** every Monday the leaderboard and the "week" restart;
a broken run is never more than six days from a fresh start. (2) **The voiceover line:**
on the first video after any gap in posting, and once a month regardless, the closing line
says "Missed a day? You're still in — the questions are still here." No "don't break the
chain" language anywhere in the factory's scripts, captions, or comments. No penalty
framing, ever.

**Why.** Lally (§1.1): a missed day does not materially damage habit formation — so a
design that treats it as a catastrophe contradicts the evidence. Duolingo's freeze (§6.3):
the protection valve is the design. The Snapchat evidence (§7.5): the break is the churn
event, and the factory's only defence is to make the break cheap.

**Falsifier.** If, after a posting gap, the follow/unfollow and view pattern shows a
disproportionate drop relative to the gap length (i.e. the audience treats the gap as an
ending, not a pause), the valve is not working and the framing must change — not the
schedule. Note: this falsifier can only be read after a real gap occurs; do not manufacture
one to test it.

**Test design.** No A/B test — this is a standing rule, not a variable. Monitor: views and
follows in the 7 days after any posting gap, against the pre-gap baseline.

### 9.9 What the factory will NOT build (the refusal list)

The following are refused, with reasons, so that a future run does not re-propose them as
"obvious" improvements:

1. **A personal viewer streak.** The factory cannot know a viewer's history (§1.3); any
   on-screen claim of one would be a fabrication. Refused on honesty grounds.
2. **Pay-to-repair or grind-to-repair.** No mechanic that charges the viewer — money,
   gems, comments, or attention — to restore a broken run. Refused on exploitation grounds
   (§8.2) and because Duolingo's paid repair is the one part of its system that does not
   transfer (§6.3).
3. **A global or all-time leaderboard.** Refused on Hanus & Fox (§7.3): it demotivates
   everyone except the top.
4. **Countdown, hourglass, or "about to expire" pressure.** Refused on the Snapchat
   evidence (§7.5) and the minor-audience constraint (§8.3). The factory has no expiring
   asset to warn about.
5. **Streak-shaming or loss-threat language** ("don't break the chain", "you'll lose
   everything", "Day 60 or nothing"). Refused on SDT autonomy grounds (§2.3) and on
   Lally's missed-day finding (§1.1).
6. **Variable prizes, loot, or randomised payouts.** Refused on §4.1: a slot machine with
   no learning attached is not a quiz.

### 9.10 How return will be measured (the honest metrics)

The factory cannot measure habit formation (§1.1) or per-viewer return (§1.3). It will
measure the following proxies, in this order of trust, and will not claim more for them
than they support:

1. **Score-comment rate** (comments reporting a score ÷ views). Primary return-loop
   metric. It requires the attempt, so it is the least gameable proxy available.
2. **Follows per view.** A follow is the closest observable to "I will come back".
   Noisy (follows also reflect a single good video), but directionally informative over
   weeks.
3. **Profile visits per view.** A viewer who visits the profile is looking for more
   rounds — a return signal.
4. **Repeat commenters** (manual sampling, weekly). The only direct evidence of the
   same person returning. Expensive to collect, so sampled, not counted exhaustively.
5. **Completion.** Necessary but not sufficient: a viewer can complete without returning,
   and the return loop must never trade completion for return (§7.2).

A return-loop test wins only on **score-comment rate AND follows per view together**,
with completion not falling — the same two-leg structure as the experiment protocol's win
condition, extended to the return problem. A test that wins on views alone has not
demonstrated return; it has demonstrated reach.

---

## 10. Rules adopted from Module 4

1. **The ritual is the cue; keep it fixed.** Same time, same opening, same round shape,
   same closing, every day. Vary the questions, never the ritual. [ACADEMIC — Wood &
   Rünger 2016; INFERENCE for the feed application]
2. **Ability first, motivation last.** The return behaviour must be completable in one
   comment ("7/10") in under five seconds; never add a step to the return path.
   [PRACTITIONER — claim, Fogg B=MAP; INFERENCE for the feed application]
3. **The counter is the series', never the viewer's.** On-screen day-counts name the
   series day. No on-screen claim about a viewer's personal streak, ever.
   [INFERENCE from §1.3; factory boundary: no deception]
4. **Celebrate the count; never threaten its loss.** No "don't break the chain", no
   countdown, no loss-threat language in scripts, captions, or comments.
   [ACADEMIC — Lally et al. 2010 missed-day finding; INFERENCE for the wording rule]
5. **A missed day is a pause, not a failure.** The weekly reset and the "you're still
   in" line are standing design, not a fix. [ACADEMIC — Lally et al. 2010; INFERENCE]
6. **The score must mean the same thing every day.** Same number of questions, same
   difficulty mix, same scoring — or the score stops being a mastery signal.
   [INFERENCE from §4.3; factory rule]
7. **Leaderboards are weekly, opt-in, segmented, and topless of shame.** Weekly reset;
   only commenters who posted a score; top three plus most improved; no bottom, no
   all-time board, no naming of low scorers. Launch only after 4 weeks of ≥10 score
   comments per week. [ACADEMIC — Hanus & Fox 2015; Toda et al. 2018; INFERENCE]
8. **SDT is the veto.** Any mechanic that fails autonomy, competence, or relatedness is
   dropped even if it would raise short-term return signals. [ACADEMIC — Deci & Ryan;
   Deci, Koestner & Ryan 1999; factory rule]
9. **Extrinsic mechanics stay light.** The questions are the reward; points, counters,
   and boards are the frame. If the extrinsic layer ever becomes the reason to watch,
   it has displaced the quiz and must be cut back. [ACADEMIC — Kurnaz 2025; INFERENCE]
10. **One video a day is the ask — never more.** The loop must not ask a viewer, and
    especially a minor viewer, for more than one round a day, and must not chain the
    day's videos into a single session. [OFFICIAL — TikTok 60-minute teen default;
    INFERENCE for the cap]
11. **A return-loop test wins only on score-comment rate AND follows per view, with
    completion not falling.** Views alone never demonstrate return. [INFERENCE; factory
    measurement rule]
12. **Do not cite the Duolingo churn figures (47% → 28%) or the "2016 Frontiers in
    Psychology streak study".** Both failed verification in this module (§6.1–6.2).
    The corrected streak citation is Huynh & Iida (2017). [UNPROVEN — withdrawn claims]

---

## 11. What this does NOT prove

1. **Nothing here is proven about our format.** No video of ours has return, follow, or
   comment data. Every design input in §9 is a hypothesis with a falsifier, not a finding.
   The module's level is LEARNING, not TESTED, and it stays there until EXP-R1–R7 report.
2. **Gamification does not prove learning.** The meta-analytic record (§5) shows
   engagement gains more reliably than learning gains, and the largest numbers (Özdemir
   2025) come from classrooms, not feeds. A return loop that raises comments without
   raising scores reported, recognition of returning questions, or correct answers has
   bought engagement, not learning — and the factory should say so.
3. **Streaks do not prove habits.** Lally's median is 66 days to an automaticity plateau,
   with a 18–254 day range, for a simple daily health behaviour in a stable context. A
   TikTok quiz is not that behaviour, and a 7-day experiment window cannot measure habit
   formation. Any claim that the factory has "built a habit" before ~2 months of daily
   posting is unsupported.
4. **Duolingo does not prove the factory's loop will work.** Duolingo is an app with
   accounts, notifications, stored streaks, and a paid repair economy. The factory has
   none of those. The transfer is partial by construction (§1.3, §6.3), and the churn
   figures that were supposed to quantify the transfer do not survive verification.
5. **The ethics line is a design stance, not a proof of harmlessness.** The refusal list
   (§9.9) and the SDT veto (Rule 8) reduce the risk of building a compulsion loop; they
   do not guarantee it. The real test is the audience data — especially the minor
   audience — and the factory must be willing to kill a mechanic that the data shows is
   producing empty engagement (§7.1, §7.5), even if it raises views.
6. **The four models do not agree.** Fogg, Eyal, SDT, and Wood & Rünger pull in different
   directions (§2.4), and the synthesis in this module is the factory's judgement, not a
   consensus in the literature. If the data contradict the synthesis — for example, if
   the leaderboard helps rather than harms — the data win and the synthesis is revised.

---

## 12. What we could not verify

1. **The Duolingo churn figures (47% → 28%).** Attempted and failed (§6.2): no primary
   source, inconsistent vendor numbers, and the attributing sources misstate checkable
   DAU figures. Labelled [UNPROVEN] and withdrawn from factory use.
2. **The "2016 Frontiers in Psychology streak study".** Attempted and failed (§6.1): no
   matching paper exists; the real paper is Huynh & Iida (2017). Scan 1's citation is
   corrected, not merely doubted.
3. **The "1.6% DAU increase from a red-dot notification" claim.** Vendor blog only, no
   cited test or primary source. [UNPROVEN]; not used.
4. **The Kurnaz (2025) meta-analysis details.** Abstract and secondary summary read;
   full text not read. The extrinsic-greater-than-intrinsic finding is used with that
   caveat, and is not load-bearing on its own (it is consistent with Deci, Koestner &
   Ryan 1999, which was read via secondary summary of its 128-study result).
5. **The Frontiers in Education (2026) systematic review details.** Abstract read via
   the journal site; the enabling/undermining configurations are reported from the
   abstract. Used as supporting evidence, not as a load-bearing claim.
6. **No feed transfer anywhere in this module.** No study found measures return,
   following, or per-viewer retention for short-form quiz video. Every application in §9
   is an inference from classrooms, apps, and labs to a feed, labelled as such.
7. **Flow theory for the difficulty ladder.** The ladder (§9.5) is motivated by the
   challenge–skill balance idea (Csikszentmihalyi); the primary flow literature was not
   read in this module, and flow is used as a lens, not as evidence. If the ladder test
   (EXP-R5) needs a theoretical defence, read the flow literature first.
8. **TikTok's teen defaults as [OFFICIAL].** The defaults are TikTok's own, as published
   in its October 2025 guide for parents and reproduced by the National PTA; the factory
   did not open TikTok's own Safety Center pages directly in this module. The figures
   (60-minute default, private by default, no DMs under 16, muted notifications) are
   consistent across three independent secondary readings (PTA, safemama's 12 Nov 2026
   read of TikTok's support pages, and the October 2025 PTA guide), but the label
   rests on TikTok's publication as reproduced, not on a direct read.
9. **Duolingo's DAU growth deceleration sequence through 2025.** The Q2 2025 figures
   (47.7M DAUs, +40%) are verified from Duolingo's own shareholder letter. The full
   quarterly sequence (49% → 40% → 36% → ~30%) is reported from a 2026
   securities-litigation notice summarising company disclosures, not from the filings
   themselves; used only as context in §6.4, not as a load-bearing claim.
10. **Whether the factory's audience is in fact largely minors.** The factory has no
    audience data yet. The minor-audience design constraints (§8.3) are adopted on the
    precautionary basis that a material share of a US TikTok quiz audience will be 13–17,
    not on measured demographics. M5 (US audience study) should test this.

---

## Sources

**Academic — primary sources read directly (full text or abstract from the journal/PMC)**

- Wood, W., & Rünger, D. (2016). Psychology of habit. *Annual Review of Psychology*, 67,
  289–314. https://doi.org/10.1146/annurev-psych-122414-033417 — Habits as
  context–response associations built by repetition in a stable context; habits as the
  efficient default mode; three interfaces between habit and goal pursuit. Abstract and
  review PDF read.
- Lally, P., van Jaarsveld, C. H. M., Potts, H. W. W., & Wardle, J. (2010). How are
  habits formed: Modelling habit formation in the real world. *European Journal of Social
  Psychology*, 40(6), 998–1009. https://doi.org/10.1002/ejsp.674 — N = 96; median 66
  days to 95% of automaticity plateau, range 18–254 days; a single missed day did not
  materially alter the formation curve. Paper text read via Academia.edu copy.
- Kahneman, D., & Tversky, A. (1979). Prospect theory: An analysis of decision under
  risk. *Econometrica*, 47(2), 263–291. — Loss aversion; losses treated as roughly twice
  as powerful as equivalent gains. Framework cited from the paper and standard summaries.
- Ferster, C. B., & Skinner, B. F. (1957). *Schedules of Reinforcement*. Appleton-Century-
  Crofts. — Variable-ratio schedules produce the highest, steadiest response rates and
  the greatest resistance to extinction. Framework cited from the schedules literature and
  standard textbook summaries (UCF Pressbooks, *Reinforcement Schedules*).
- Deci, E. L., Koestner, R., & Ryan, R. M. (1999). A meta-analytic review of experiments
  examining the effects of extrinsic rewards on intrinsic motivation. *Psychological
  Bulletin*, 125(6), 627–668. — 128 studies; tangible, expected, contingent rewards
  reliably undermined intrinsic motivation for interesting tasks. Result read via secondary
  summaries; full text not read.
- Ryan, R. M., & Deci, E. L. (2000). Self-determination theory and the facilitation of
  intrinsic motivation, social development, and well-being. *American Psychologist*,
  55(1), 68–78. — Autonomy, competence, relatedness as innate needs; the motivation
  continuum from controlled to autonomous. Framework cited from the paper and standard
  summaries.
- Hanus, M. D., & Fox, J. (2015). Assessing the effects of gamification in the classroom:
  A longitudinal study on intrinsic motivation, social comparison, satisfaction, effort,
  and academic performance. *Computers & Education*, 80, 152–161.
  https://doi.org/10.1016/j.compedu.2014.08.019 — 71 students, 16 weeks, two courses;
  the leaderboard-and-badges course showed less motivation, satisfaction, and empowerment
  over time and lower final exam scores, mediated by intrinsic motivation. Abstract and
  full text read via PsycNet and Academia.edu copies.
- Toda, A. M., Valle, P. H. D., & Isotani, S. (2018). The dark side of gamification: An
  overview of negative effects of gamification in education. In *Higher Education for All*
  (HEFA 2017), Springer. https://link.springer.com/chapter/10.1007/978-3-319-97934-2_9 —
  Systematic mapping; 4 negative effects (loss of performance most common); leaderboard
  the most cited element across almost all negative effects. Abstract and mapping tables
  read.
- Sailer, M., & Homner, L. (2020). The gamification of learning: A meta-analysis.
  *Educational Psychology Review*, 32, 77–112. https://doi.org/10.1007/s10648-019-09498-w
  — Small effects: cognitive g = 0.49, motivational g = 0.36, behavioural g = 0.25;
  game fiction and social interaction as moderators. Abstract and results read via OHSU
  library record.
- Özdemir, O. (2025). Kahoot! Game-based digital learning platform: A comprehensive
  meta-analysis. *Journal of Computer Assisted Learning*, 41(1), e13084.
  https://doi.org/10.1111/jcal.13084 — 43 studies, 3,353 students; achievement 0.772,
  retention 1.492, motivation 0.960, anxiety −0.338, attitude 0.678. Abstract and results
  read via ERIC (EJ1459023) and the journal record.
- Huynh, D., & Iida, H. (2017). An analysis of winning streak's effects in language
  course of "Duolingo". *Asia-Pacific Journal of Information Technology and Multimedia*,
  6(2), 23–29. — Game-refinement analysis, ~1,000 users, three courses; streaks boosted
  motivation and attention, more for advanced than beginner learners. Full text read via
  JAIST repository PDF.
- Van Essen, E., & van Ouytsel, J. (2023). Snapchat streaks — How are these forms of
  gamified interactions associated with problematic smartphone use and fear of missing out
  among early adolescents? *Telematics and Informatics Reports*, 12, 100098. — N = 2,483
  early adolescents (mean age 13.46); streak engagement associated with problematic
  smartphone use; FOMO, problematic use, and self-control correlated (weakly) with number
  of streak partners and streak length. Abstract read via DOAJ.
- Kurnaz, F. (2025). A meta-analysis of gamification's impact on student motivation in
  K-12 education. *Psychology in the Schools*. https://doi.org/10.1002/pits.70056 —
  Significant effect on motivation, greater for extrinsic than intrinsic motivation.
  Abstract and secondary summary read; full text not read.
- Gamification and self-regulated learning in digital educational environments: a systematic
  review using an engagement dynamics–systems integration lens. *Frontiers in Education*
  (2026). https://www.frontiersin.org/journals/education/articles/10.3389/feduc.2026.1939666/full
  — 44 empirical studies, 2020–2025; enabling configuration (adaptive challenge, meaningful
  choice, immediate goal-referenced feedback, facilitation) vs undermining configuration
  (sustained competition, reward salience, limited personalisation); explicit dark-side
  pathway. Abstract read.
- Jiang, X., Rollinson, J., Plonsky, L., Gustafson, E., & Pajak, B. (2021). Duolingo
  efficacy study. *Foreign Language Annals*, 54(4). — 225 learners, ACTFL reading and
  listening tests after beginner courses; reading at intermediate-low, listening markedly
  weaker; speaking/writing not assessed. Cited via secondary summaries; full text not read.
- Vesselinov, R., & Grego, J. (2012). Duolingo effectiveness study: Final report. —
  Company-funded, never peer-reviewed, no control group; 88 analysed from 556 starters;
  34-hour figure is a mean (8.1 points/hour) with a median of 3.9 points/hour. Report text
  read via Doczz copy; cited here only to correct the record.

**Practitioner — books and frameworks (claims, not data)**

- Duhigg, C. (2012). *The Power of Habit: Why We Do What We Do in Life and Business*.
  Random House. — Cue–routine–reward loop; craving as the engine. Study guide read via
  the author's site.
- Fogg, B. J. (2009). A behavior model for persuasive design. *Proceedings of Persuasive
  Technology 2009*; expanded in *Tiny Habits* (2019). — B = MAP; ability over motivation;
  spark/facilitator/signal prompts. Framework read via secondary summaries
  (thebehavioralscientist.com; thedecisionlab.com).
- Eyal, N. (2014). *Hooked: How to Build Habit-Forming Products*. Portfolio. — Trigger,
  action, variable reward (tribe/hunt/self), investment; the Manipulation Matrix
  (facilitator/peddler/entertainer/dealer). Framework read via the author's interviews
  (American Press Institute; Adobe blog; Fast Company) and secondary summaries.
- Pocket Linguist (2026). Why Duolingo's gamification works (and when it doesn't).
  https://dev.to/pocket_linguist/why-duolingos-gamification-works-and-when-it-doesnt-1d4 —
  Failure modes read directly: streak speed-running, XP optimising quantity over quality,
  leaderboard segmentation by engagement level, the plateau problem, the proxy-metric
  problem. Practitioner analysis, no original data.

**Official — company and platform sources**

- Duolingo, Inc. Q2 2025 shareholder letter. — 47.7M DAUs (+40% YoY), 128.3M MAUs
  (+24%), 10.9M paid subscribers (+37%), $252.3M revenue (+41%). Read via Quartr-hosted
  PDF of the letter.
- Duolingo, Inc. Form 10-K for the fiscal year ended 31 December 2024. SEC.
  https://www.sec.gov/Archives/edgar/data/1562088/000156208824000048/duol-20240228.htm
  (8-K with FY2023 results) and the FY2024 10-K via ProxyVote. — Reports DAU/MAU/paid
  subscribers; does **not** report a monthly churn rate. The absence of a churn disclosure
  is itself the verification finding in §6.2.
- Duolingo Help Center. "What is a streak?" https://www.duolingo.com/help/what-is-a-streak
  — Streak definition, streak freeze (must be equipped in advance), streak repair (gems).
- Duolingo Engineering Blog. "Protecting streaks from site issues" (Big Red Button).
  https://blog.duolingo.com/protecting-streaks-from-site-issues/ — "Streaks are a mechanic
  designed to encourage daily use"; the freeze mechanism; repairing streaks interrupted by
  outages because learners "may feel cheated out of their hard work".
- TikTok. Guardian's Guide / teen safety settings, October 2025, as reproduced by the
  National PTA. https://www.pta.org/docs/default-source/files/programs/pta-connected/2025/cwk/tiktok-5-page-guide-for-parents.pdf
  and https://www.pta.org/docs/default-source/files/programs/pta-connected/2025/cwk/tiktok-1-page-guide-for-parents.pdf
  — Minimum age 13; private by default for 13–17; 60-minute daily screen-time limit by
  default for under-18s; no DMs under 16; notifications muted overnight; under-13 curated
  experience in the US. TikTok's own publication as reproduced; factory did not open
  TikTok's Safety Center directly (§12.8).
- TechCrunch (6 June 2024). "TikTok is testing Snapchat-like streaks."
  http://techcrunch.com/2024/06/06/tiktok-is-testing-snapchat-like-streaks/ — TikTok
  confirmed testing DM streaks (badge + count after 3 consecutive days; ends after 24
  hours without a message; nudges before expiry; can be disabled in settings).

**Practitioner — with data (surveys and studies reported with method)**

- Bits of Freedom (March 2026 study, reported April 2026). How young people are influenced
  by gamification on Snapchat. https://edri.org/our-work/new-study-reveals-how-young-people-are-influenced-by-gamification-features-on-snapchat/
  — Online questionnaire, N = 300 young people aged 13–21, plus 8 interviews; 86% maintain
  Snapstreaks; 51% would feel bad if the other person broke it; 25% paid to restore a
  streak; 42% would remove the Snapstreak if they could; a third say it affects screen time.
- Hristova, D. et al. (2022). "Why did we lose our Snapchat streak?" Social media
  gamification and metacommunication. — In-depth interviews, N = 25 pupils aged 14–18;
  maintaining streaks shaped when teens communicated and what they sent, including
  messages whose only purpose was preserving the count. Abstract read via ResearchGate.

**Practitioner — claims (used only where labelled, or as failed verifications)**

- Guul Games. "Gamification in e-learning apps: examples and results."
  https://guul.games/blog/games-for-e-learning-apps-a-strategic-guide-2025 — Source of the
  47% → 28% churn claim ("according to SEC filings and StriveCloud analysis") and the
  1.6% red-dot DAU claim. Both [UNPROVEN] (§6.2); the same page misattributes Duolingo's
  DAU figures against the company's own shareholder letter.
- StriveCloud. "Duolingo gamification explained."
  https://www.strivecloud.io/blog/gamification-examples-boost-user-retention-duolingo —
  Repeats the 47% → 28% figures with inconsistent intermediate values (37% by early 2023)
  and no primary citation. [UNPROVEN].
- HistoryTools. "Unlocking the secrets of Duolingo's longest streak."
  https://www.historytools.org/docs/longest-duolingo-streak — Asserts a "2016 study published
  in Frontiers in Psychology" on streaks without a resolvable citation. [UNPROVEN] as
  stated; corrected in §6.1.
- Subscription Index. "Churn rate formula." https://www.subscriptionindex.com/guides/churn-rate
  — States Duolingo "does not disclose churn in its 10-K, only paid subscriber count";
  industry estimate of ~8–9% monthly subscriber churn. Used only for the non-disclosure
  fact.

**Internal (factory's own records)**

- `research/curiosity-science-2026-11-22.md` (Module 3, D11) — Curiosity-gap and retrieval
  science; the inverted-U; spaced retrieval and returning questions; the post-reveal dead
  zone. M4's returning-question design (§9.4) is M3's spaced retrieval applied to return.
- `research/discovery-scan-1-2026-11-22.md` (Scan 1, C2) — The starting citations for this
  module; two of its three citations are corrected here (§6.1–6.2), one verified (§5.1).
- `research/retention-hooks-2026-11-22.md` (Module 2) — Retention science and hooks;
  completion as the deciding metric; the experiment protocol's two-leg win condition, which
  §9.10 extends to return-loop tests.
- `factory/LEARNING.md` — D12 definition, key questions, links to D7/D15/D5; module queue
  (M5 next: US audience study, D4).

---

## Next module

**M5 — US audience study (D4).** Per the queue in `factory/LEARNING.md`, the next module
after M4 is the US audience study: who the audience is, what they watch, and whether *these*
mechanics (the return loop in §9, the curiosity-gap design from M3) land with *this*
audience. M5 should test two things this module could not: whether the factory's audience
is in fact largely minors (§12.10), and whether a daily quiz ritual reads as a welcome
routine or as pressure to an American viewer — the question §8.3 raises and cannot answer
from the literature alone. Output: `research/us-audience-YYYY-MM-DD.md`.
