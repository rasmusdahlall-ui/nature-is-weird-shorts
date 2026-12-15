# Strategy – Nature Is Weird
Owner: agent 1 (monetization OS). Version: 2026-12-15 (bootstrap). Next full review: first Monday of January 2027 (2027-01-04).
Related files: `IDEAS.md` (topics), `GROWTH_PLAYBOOK.md` (algorithm + tests), `MONETIZATION.md` (revenue detail), `ROADMAP_90D.md` (weekly milestones), `ACTION_PLAN.md` (this week's rules; it overrides this file).

## 1. North star + resources
**Goal:** become a YouTube Partner Program (YPP) channel that earns from Shorts, built on cartoon, fact-checked weird-nature Shorts for 13–24-year-olds. Instagram Reels is the second platform.

**YPP routes (verified 2026-12-15):**
| Tier | Requirement | Applies | Source |
|---|---|---|---|
| Lower tier (fan funding, Shopping) | 500 subs + 3 public uploads in 90 days + 3,000 watch hours/12 mo **or** 3M Shorts views/90 days | unchanged after 1 Feb 2027; Denmark included | YouTube Help 13429240 (read 2026-12-15) |
| Ads, until 31 Jan 2027 | 1,000 subs + 4,000 long-form watch hours/12 mo **or** 10M Shorts views/90 days | out of reach before the cut-off | YouTube Help 72851 (read 2026-12-15) |
| Ads, new applicants from 1 Feb 2027 | 1,000 subs + 8,000 qualified watch hours/365 days **or** 20M qualified Shorts views/90 days | **our route** | YouTube Official Blog, 10 Aug 2026; 1,000 subs unchanged per Notebookcheck (2026) – the blog itself names no sub count, so re-check on the Help page monthly |
| Shorts ad revenue sharing, from 1 Feb 2027 | 10M qualified Shorts views/90 days (every YPP channel, also after joining) | ongoing | YouTube Official Blog, 10 Aug 2026 |
Shorts-feed watch hours do not count toward the watch-hour route (Help 72851), so with Shorts only, **20M views/90 days is the only ad route**.

**Gap (our numbers, ANALYTICS.md 2026-12-14):** 5 subs, 8,741 views in 6 days, ~2 daytime Shorts/day × 890–1,250 views ≈ 2,000 views/day ≈ 180k/90 days.
- Lower tier needs ~33k views/day (≈ 17× today) and 500 subs.
- Ads need ~222k views/day (≈ 110× today) and 1,000 subs. Shorts revenue sharing needs ~111k/day.
- At today's 0.6 subs per 1,000 views, 1,000 subs needs ~1.7M views; at 2.0 per 1,000 it needs 500k.
- Honest read: Shorts views come from breakouts, not from the ~1,000-view seed test every Short now gets. The plan is to (1) raise the share of Shorts that get pushed past the seed test, (2) turn views into subs, (3) reach the lower tier first. Full ad YPP is a 6–12 month goal, not 90 days.

**Fixed resources and constraints (guardrails):** faceless; cartoons drawn in code (PIL), own synthesized music/SFX, Kokoro `am_michael` voice, Anton/Poppins fonts (LICENSES.md only); Buffer free plan: 2 YouTube/day at the 10:00 and 14:00 slots, max 3 Instagram/day, 10 scheduled, 3 channels all used; no custom Shorts thumbnails (frame 0 is the thumbnail); GitHub hosting; one scheduled run daily at 20:47 CET; free tools only (0-credit vidIQ); no filming, no long-form, no new platforms or programs without Rasmus' choice. 13+, madeForKids false, isAiGenerated false (cartoon), advertiser-friendly, every fact sourced.

## 2. Positioning
**Promise:** "The thing you believed about that animal is wrong – and the truth is weirder." 30 seconds, one animal you know, one fact you'll repeat to a friend.

**Why us vs competitors.** Searches show the niche crowded with faceless animal-facts channels and "start an animal-facts channel with AI" guides (autonolab, fluxnote, 2026), mostly stock footage + AI voice + list-of-facts. Three differentiators we can deliver:
1. **One drawn character per Short:** a big, recognisable cartoon subject at frame 0 instead of stock clips. Fully licence-clean (own work) and hard to mistake for reused content.
2. **Myth-bust + "you" angle, not fact lists:** every video tells one story with an open loop and a payoff. Our best posts so far: ostrich, banana, goldfish, camel.
3. **Receipts:** every claim has a reputable source (logged per post in LOG.md), and the descriptions can say "sources in description" – trust that fact-farm channels lack.

**Identity rules:**
- Name: "Nature Is Weird". Series tag on screen (e.g. "MYTH BUSTED", "YOU vs ___").
- Voice: funny friend talking to "you"; short sentences, contractions, one joke per video; 135–150 wpm (ACTION_PLAN range); no banned hype words.
- Visual: frame 0 = big subject + ≤ 5-word hook text (Anton, yellow emphasis words); a new palette, pose and music setting for every video (inauthentic-content guard); nothing key in the bottom 350 px.

## 3. Target viewer profile
- **Primary: 13–17**, scrolls Shorts at school breaks and after school; likes gross, funny and "wait, what?" facts; shares them in group chats; comments to pick a side.
- **Secondary: 18–24**, students and young adults; rewatch to catch a number; share "I've been lied to" myths; follow for a series.
- **What they search for:** animal names + "facts", "is it true that…", "why do [animal]…", well-known myths (goldfish memory, ostrich heads, camel humps, bulls and red).
- **Why they rewatch:** a number or reveal they missed, a loop ending that flows into the hook, a short length (ostrich 25.6 s: 57 % viewed on IG vs 18–32 % for 32–40 s reels; n = 1).
- **Why they comment:** an either/or pick with both options on screen (the channel's first comment came on the first either/or video, ostrich). Zero comments on the 22 posts before that.
- **Why they share:** "you've been lied to" – a myth they can correct a friend on.

## 4. Content pillars
Share = of 14 weekly YouTube uploads. Evidence = YouTube daytime views (ANALYTICS.md); n is small everywhere, so "early" means < 6 judged posts.
| # | Pillar | Definition | Share | Example topics | Best hook styles | Evidence |
|---|---|---|---|---|---|---|
| 1 | **Myth Busted** | a well-known belief about a well-known animal, proven wrong | 35 % (5/wk) | bulls & red, goldfish memory, camel humps, porcupines shoot quills, bats are blind | (b) myth-bust + (a) "you" | early: banana 1,218 views/0.92 likes per 100; ostrich 1,127 in 10 h + first comment |
| 2 | **You vs Animal** | your body/skill next to the animal's | 20 % (3/wk) | owl neck, cat jump, elephant memory, shark senses | (a) direct "you", scenario | early: hagfish 1,092 views/0.85 per 100; owl too early |
| 3 | **Gross but True** | poop, slime, butts, vomit – mild, non-graphic | 15 % (2/wk) | wombat cubes, sloth poop trip, cow stomachs, penguin poop jet | bold gross claim, "you" | early: wombat 1,235 (YT); sea cucumber 27 % viewed on IG |
| 4 | **Nature's Superpowers** | an extreme number or ability | 15 % (2/wk) | tardigrade, mantis shrimp, cheetah, giraffe tongue | escalating numbers, extreme claim | early: tardigrade 998 views, 1.0 per 100 |
| 5 | **Cute… with a Twist** | a cute animal with a weird reveal | 15 % (2/wk) | koala fingerprints, otters holding hands, baby flamingos | (c) quiz, "Guess…" | early: otter/koala ~0.5 per 100 (lowest like rate) → second slot only |
Plants: untested as their own pillar (banana 1,218, flytrap 890). Use only inside pillars 1/4 when the plant is well known.
Topic rule (ACTION_PLAN #2): very well-known, searched-for animals first. IDEAS.md (agent 2) ranks topics per pillar.

## 5. Formats
| Format | Structure | Length | Use when |
|---|---|---|---|
| **Myth-bust** | myth stated at 0.0 s → "the truth is weirder" loop → 3–4 proof beats → payoff → either/or | 24–30 s (short-cut) or 32–38 s | a real myth exists; default for the 10:00 slot |
| **You vs Animal** | "Your ___ could never…" → comparison beats with numbers → how it works → payoff | 32–38 s | body/skill angle; pillar 2 |
| **Quiz** | "Guess…" / "Human or ___?" on screen → 1 s of thought → reveal → why | 32–40 s | no myth exists; second video of the day |
| **Number ladder** | escalating numbers, each bigger, twist at the end | 30–38 s | pillar 4 |
| **Gross-out explainer** | gross claim → how → escalation → bonus twist | 30–38 s | pillar 3, non-graphic only |
| **Ranking (untested)** | "3 animals that…" countdown, #1 payoff | 30–40 s | test only after ≥ 6 judged posts of the others; proposal for agent 4 |
| **Part 2 (untested)** | follow-up to a winner, same series tag, new fact | same as the original | a Short beats 2× the median views after 48 h |

## 6. Upload strategy
- **Cadence:** 2 YouTube Shorts/day in the 10:00 and 14:00 Copenhagen slots (times staggered, e.g. 10:05/14:15, so no rolling 24 h holds 3 uploads). Never after 16:00: every evening upload got ≤ 3 views (3 of 3), every daytime one 890–1,250.
- **Instagram:** the same 2 videos as Reels at about the same times (max 3/day on Buffer); caption hook first, no #shorts.
- **Length mix (ACTION_PLAN #3):** odd dates = one short-cut (24–30 s) in the 10:00 slot; everything else 32–40 s. After ≥ 6 short-cuts, if they beat long reels on IG views/post by ≥ 30 %, switch IG to short-cuts daily (pre-approved).
- **Hook rule:** at least one (a) "you" or (b) myth-bust hook per day; (c) quiz / (d) number only as the second video.
- **Pillar rotation per week (14 slots):**
| Day | 10:00 | 14:00 |
|---|---|---|
| Mon | Myth Busted | Superpowers |
| Tue | Myth Busted | You vs Animal |
| Wed | Gross but True | Cute twist |
| Thu | Myth Busted | You vs Animal |
| Fri | Myth Busted | Superpowers |
| Sat | Gross but True | Cute twist |
| Sun | Myth Busted | You vs Animal |
Swap within a day freely; keep the weekly shares.

## 7. Retention framework (enforced by agents 3 and 5)
1. **First second:** frame 0 = big recognisable subject + hook text; hook (≤ 8 words) spoken from 0.0 s; no title card, no fade.
2. **Open loop:** tease ≤ 3 s in ("the truth is weirder"), paid off in the last third.
3. **Pattern breaks:** new visual every 2–3 s in the first 10 s, then every 3–5 s; 7–9 beats.
4. **Payoff + bonus twist:** the best fact comes last, not first.
5. **Loop ending:** the last line flows back into the hook so a replay feels seamless.
6. **Question:** either/or, ≤ 8 words, spoken + on screen (both options in yellow) + last caption line.
7. **QC gates:** preview QC and final QC (agent 5): text safe zones, 1080×1920/30 fps, ≤ 4 MB, −25 to −15 dB, unique palette/art/music vs the last 3 videos.

## 8. Growth systems
- **Series:** on-screen series tags per pillar ("MYTH BUSTED", "YOU vs ___", "GROSS BUT TRUE"). Viewers learn what to expect and follow for more of a series. Numbered episodes once a series has ≥ 6 posts.
- **Winner follow-ups:** any Short at ≥ 2× the median YT views after 48 h gets a "Part 2" within 7 days (same animal or same myth type). Agent 4 owns the rule; agent 2 queues the topic.
- **Comment-to-content loop:** the daily analytics read pulls the comment picks; the most-picked option, or a question a viewer asks, becomes an IDEAS.md entry tagged "from comments". Say so in the video ("You asked…") – it rewards commenting.
- **Subscriber conversion:** follow line on every third video, after the question, ≤ 1 s (ACTION_PLAN #5); the series tag gives a reason to follow; consistent frame-0 style makes the channel recognisable in the feed. Target ≥ 1.5 subs per 1,000 views.
- **Search:** titles name the animal + the myth people type ("Camel humps don't hold water"); YT caption 2–4 sentences with the animal name and 5–6 hashtags starting with #shorts.
- **Instagram cross-play:** same videos; IG favours shorter cuts and stronger first 3 s (IG % viewed 18–32 % for long reels vs 57 % for the 25.6 s ostrich). IG caption: hook line first, 5–8 hashtags, either/or question. Followers are not measured yet (no free source) – see KPIs.
Details and experiments: `GROWTH_PLAYBOOK.md`.

## 9. Monetization plan (summary – detail in `MONETIZATION.md`)
| Stage | Gate | What opens | Our focus |
|---|---|---|---|
| 0. Engine (now → ~Feb 2027) | – | nothing | break out of the ~1,000-view seed band; subs/1,000 views ≥ 1.5 |
| 1. Lower tier | 500 subs + 3M Shorts views/90 days (+ 3 uploads/90 days) | memberships, Super Thanks, Shopping (needs Rasmus' choice to apply) | first income test; proves the YPP review passes on our content |
| 2. Ad YPP | 1,000 subs + 20M Shorts views/90 days (or 8,000 long-form watch hours) | ad revenue on long-form; Shorts share only at ≥ 10M/90 days | sustain ≥ 111k views/day |
| 3. Diversify | stage 2 + stable views | sponsorships, licensing the cartoon style, own products | Rasmus' choice only |
Shorts RPM is low: $0.02–1.48 per 1,000 views across niches (AIR Media-Tech, 274 channels, Sep 2026). 20M Shorts views/90 days would be in the hundreds to low thousands of dollars per quarter, so the watch-hour route (long-form) is worth a decision – see Forslag.
Monetization safety: LICENSES.md assets only, own wording, advertiser-friendly, title matches the video, no duplicate uploads (the wombat duplicate is still live – see Forslag).

## 10. Weekly execution schedule
| Run | When | What happens (agents) | Output |
|---|---|---|---|
| Daily | every day 20:47 CET | agent 7 daily read → if a YT slot is free (N > 0): agent 3 briefs → scripting + preview render → agent 5 preview QC → final render → agent 5 final QC → commit + schedule on Buffer for tomorrow 10:00/14:00 (YT + IG) | videos/, LOG.md, ANALYTICS.md row |
| Monday | every Monday | daily + agent 4 (growth), agent 7 weekly, agent 8 (90-day coach); agent 2 if IDEAS.md < 40 unused | GROWTH_PLAYBOOK.md, ROADMAP_90D.md, ACTION_PLAN.md (orchestrator) |
| Monthly | first Monday | Monday + agent 1 (this file), agent 2 (ideas), agent 6 (monetization), agent 7 monthly | STRATEGY.md, IDEAS.md, MONETIZATION.md |
| Monthly check | same run | re-check YPP thresholds on official pages; compare KPIs below; one strategy change at most unless the data is clear | "Strategy changes" log |

## 11. KPIs
Baseline = ANALYTICS.md weekly analysis 2026-12-14 (2nd half of week 1). Targets are dated from 2026-12-15. YT % viewed is not available via Buffer; read it free if a source appears, otherwise judge with IG % viewed.
| KPI | Baseline | 30 days (2027-01-14) | 60 days (2027-02-13) | 90 days (2027-03-15) |
|---|---|---|---|---|
| YT views/post (median, posts ≥ 48 h) | 951 | 1,500 | 3,000 | 6,000 |
| YT Shorts ≥ 10k views (cumulative) | 0 | 2 | 8 | 20 |
| YT views, rolling 90 days | ~9k | 60k | 250k | 1M (stretch 3M = lower tier) |
| IG % viewed (median) | 35 % | 40 % | 45 % | 50 % |
| IG views/post (median) | 116 | 200 | 400 | 800 |
| YT subs per 1,000 views | 0.6 | 1.0 | 1.5 | 2.0 |
| YT subscribers | 5 | 75 | 250 | 600 (stretch 1,000) |
| Comments per 1,000 views (YT) | 0.26 | 1.0 | 2.0 | 3.0 |
| Likes per 100 views (YT) | 1.00 | 1.1 | 1.3 | 1.5 |
| IG followers | not measured | measure a baseline | +100 vs baseline | +300 vs baseline |
If the 30-day targets miss by > 50 % on views/post, the January review changes the formats/pillar mix, not the cadence (the cadence is capped by Buffer).

## 12. Strategy changes
| Date | Change | Why | Evidence |
|---|---|---|---|
| 2026-12-15 | First STRATEGY.md (bootstrap). Route set to the post-1-Feb-2027 rules: lower tier (500 subs + 3M Shorts views/90 days) as the first milestone, ad YPP via 20M Shorts views/90 days (or 8,000 long-form hours if Rasmus picks long-form). 5 pillars with Myth Busted at 35 %; pillar rotation table; KPIs for 30/60/90 days. | The old 10M/90-day route can't be reached before the 1 Feb 2027 cut-off; Shorts-only means 20M views is the only ad route. | YouTube Official Blog 10 Aug 2026; YouTube Help 72851 + 13429240 (read 2026-12-15); ANALYTICS.md 2026-12-09→14 |

## Forslag (kræver dit valg)
1. **Long-form watch-hour route:** a weekly 5–8 min compilation ("7 animal myths you still believe") built from our own Shorts with new linking narration. It would count toward 8,000 watch hours (Shorts-feed hours don't) and long-form ads pay much more than Shorts. Costs: one of the 2 Buffer YouTube uploads that day, and long-form is your call. Recommended to test from January.
2. **Apply for the lower tier** (memberships/Super Thanks/Shopping) as soon as 500 subs + 3M Shorts views/90 days are reached. Needs your yes when the time comes.
3. **Delete the duplicate wombat upload** (shareNow 2026-12-10, 0 views) in YouTube Studio, so the channel holds no duplicate uploads before a YPP review. Manual step only you can do.

Sources: blog.youtube "YouTube Partner Program updates 2027: new opportunities to earn" (10 Aug 2026); support.google.com/youtube/answer/72851 and /13429240 (read 2026-12-15); notebookcheck.net "YouTube's 8,000-hour rule also has a catch for existing channels" (2026); air.io "YouTube Shorts RPM niche-by-niche" (17 Sep 2026); search results: blog.autonolab.com (Jan 2026), fluxnote.io animal-facts guides (2026).
