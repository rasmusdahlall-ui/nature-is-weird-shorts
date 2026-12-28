# Growth playbook – Nature Is Weird
Owner: agent 4 (Growth & Algorithm). Updated 2026-12-28 (weekly run; first version 2026-12-15, rewrite 12-21). The Experiments log (§6) is append-only.
Channel data: agents/inbox/2026-12-28_buffer_sent.json (Buffer sent 12-14 → 12-28) + 2026-12-28_vidiq.json (**11 subscribers, 22,400 views, 25 videos**) + ANALYTICS.md 12-22 → 12-27.
Judged window (≥ 48 h, 12-14 → 12-25, n = 12 per platform): **YT median 1,058** (704–1,403); **IG median 164.5** (112–1,597). Too early: polar bear YT 763 @ 8.6 h / IG 285 @ ~31 h; turtle IG **1,185 @ ~7 h** (reach 1,028, 33 % viewed) = second IG breakout.

## 1. How Shorts and Reels distribution works
Sources: [S1] OutlierKit "YouTube Shorts algorithm in YouTube's words" (Todd Sherman, Shorts lead, Creator Insider 2023-08-23; YouTube posts 2026-08-19, 2026-10-01; read 12-15). [S2] vidIQ blog "How does the YouTube Shorts algorithm work" (updated 2026-10-09). [S3] PPC Land on the TeamYouTube originality post (2026-10-01). [S4] SocialPilot "Instagram Reels algorithm" (Sept 2026). [S6] Search Engine Journal, "YouTube Shorts algorithm may now favor fresh over evergreen" (2025-12-05). [S7] Keywords Everywhere "Instagram algorithm updates: confirmed changes and debunks" (read 2026-12-21). [S8] Social Media Today / BetaNews "Instagram limits hashtags to five per post" (2025-12-19). [S9] Buffer "How often to post on Instagram", 2.1M posts (2025-08-13).

**YouTube Shorts**
- A new Short goes to a small seed audience; reach grows only if that audience chooses to view and keeps watching. "The audience is the algorithm." [S1]
- First gate: **viewed vs swiped away**. Then avg % viewed (> 100 % = loops) and engagement (likes, comments, shares, subs). No weights are published; any "X counts 3×" claim is rumour. [S1][S2]
- Every start/replay is a view since 2025-03-31; only engaged views count for YPP. [S1]
- CTR/impressions matter little on the Shorts feed (no thumbnail click); title/metadata matter for Search and related surfaces. [S2]
- No posting-count threshold, no ideal length, hashtags optional; "time of day doesn't matter" (Sherman). [S1] Our data: time inside 10–16 CET doesn't matter; after 17:00 it did (§2).
- Re-uploads and duplicates lose reach (originality push from 2026-10-01). [S1][S3]
- Shorts older than ~28–30 days may be shown less (fresh-over-evergreen). **Rumour/working theory** (Mario Joos, unconfirmed by YouTube). [S6] Our Shorts settle by day 2–3 (+14–24 % into day 3).
- **Shorts series** (seasons/episodes, sequential playback) live globally on TV/mobile/web since 2026-11-19; custom Shorts thumbnails in the Studio mobile app since 2026-11-23. No Shorts ranking change listed for Dec 2026. [S10][S11] Both are set in YouTube Studio, not via Buffer → Forslag.

**Instagram Reels**
- Mosseri's top signals (Jan 2025): watch time, likes per reach, **sends per reach** (sends weigh most for non-followers). The "sends = 3–5× likes" multiplier is debunked. [S4][S7]
- Since Oct 2026 Instagram ranks **sequences** of Reels, not each Reel alone; ~45 % of recommended Reels are < 1 day old (Meta Q3 call, 2026-10-21). Fresh posts are favoured. [S7]
- **Max 5 hashtags per post/Reel** since Dec 2025; hashtags signal topic, they don't boost reach. [S7][S8] Our IG captions use 7 → see proposal.
- From 2026-12-02 unlabeled *realistic* AI content is blocked from recommendations. Our code-drawn cartoons are not realistic; keep the AI-voice disclosure correct anyway. [S7]
- Reposted content without material edits loses recommendations (Apr 2026). [S7]
- More posts per week → higher reach per post and faster follower growth (feed data, Reels not split out; 10+/week ≈ +24 % reach per post vs 1–2). [S9] No sign that extra posts cannibalise.
- Trial Reels need ≥ 1,000 followers → not available to us. [S4]
- "Comment KEYWORD" prompts are widespread (mostly to trigger link DMs); creators report big comment counts no longer lift reach; Meta gave no reach statement. [S12] → comments are a weak lever for us; sends/saves/watch time matter more. [S4][S7]
- Sources added 12-28: [S10] AIR Media-Tech "2026 YouTube algorithm updates month by month" (updated 2026-12-04). [S11] MediaPost "YouTube rolls out Shorts series subscriptions" (2026-10-28); TechCrunch Shorts series (2026-09-23). [S12] Fast Company "How 'comment' commandeered your Instagram feed" (2026-12-11).

**What this means for us (12-28):** YouTube still gives each daytime Short a seed test and rarely expands (judged 704–1,403, median 1,058; only dog > 1,300; plant/object topics lowest: mistletoe 755, tree 704). Instagram = low floor (median 164.5) with a fat tail: reindeer 1,597, turtle 1,185 (7 h), ostrich 632 (12-13), dog 348. The tail tracks **topic** (a myth "everyone learned from cartoons/childhood" about a famous animal), not length (reindeer + turtle are both long) and not famous names (turtle has none). YouTube = protect the floor with animal topics; Instagram = more cartoon-myth shots on goal.

## 2. Our levers mapped to the metrics
| Lever | Metric it moves | Our evidence (inbox 12-28 / ANALYTICS; 12-21 notes kept where unchanged) | Current rule |
|---|---|---|---|
| Slot / send time | YT seed test runs at all | 10:0x CET n = 6 mean 1,091; 14:00–16:06 n = 7 mean 1,081; banana 16:06 = 1,221; ≥ 18:00 n = 3 ≤ 5 views | YT 09–16 only, drifting +15 min/day (1/24 h cap) |
| Frame 0 + hook | Viewed vs swiped | Hook test kept 12-19: "you"/myth n = 7 1,137 YT views, 1.07 likes/100 vs others n = 6 1,057, 0.80 | (a)/(b) on every video |
| Length / short-cut | % viewed, IG reach | IG short-cut median 239 vs long 156.5 (+53 %, n = 6 incl. polar bear @ 31 h vs 8); % viewed ~43 vs ~31. Mean 288 vs 351: both breakouts are long (reindeer 39.1 s, turtle 38.6 s). YT median 1,006 vs 1,092 (no effect) | Odd dates short-cut (E1); decision 12-29 → see §6 |
| Topic angle | IG reach, sends | IG top 4 = reindeer 1,597, turtle 1,185 (7 h), ostrich 632, dog 348: 3 are childhood/cartoon myths about famous animals. Plant/object topics bottom on YT (755, 704) | Well-known animals + myth; cartoon-myth lane proposed (E9) |
| Comment ending | Comments | Either/or: 3 / ~16.5k views (#11–#19). "Type A or B" (#20–#25): **0 / 6,924 views** | Stop spoken "Type A or B" → caption question (E8) |
| Follow line | Subs / 1,000 views | 0.49 overall (11 / 22,400); 12-21 → 12-28 +4 subs on +6,106 views = 0.66 marginal (without follow line); daily swings ±2 | Stopped (E4 failed) |
| Series tag | Subs, recognisability | Still not tested. YouTube Shorts series (seasons) exist since 11-19 but need Studio [S10] | Proposal E7 (re-proposed) |
| Caption / hashtags | IG topic match, search | IG ≤ 5 hashtags since 12-21 (turtle carried 5); IG shares 2 in 12 judged reels | ≤ 5 IG hashtags (kept) |
| Cadence | Total reach | YT 1 per rolling 24 h (fixed); IG 3/day, we use 1 | Proposal E5 |

**Blind spot:** Buffer gives no YouTube viewed-vs-swiped, avg view duration or traffic source; no per-video subs. Proxies: YT likes/100, IG avg watch/% viewed, channel subs from vidIQ.

## 3. Testing method
1. **One variable per test**, and at most one adjustable-rule change per week. Tests may overlap only if split independently (length by date parity, hook by topic).
2. **Sample:** ≥ 6 posts per variant, each ≥ 48 h old at the read. Fewer = "too early".
3. **Same slot mix** per variant, or compare per slot. Evening YouTube never counts.
4. **Metrics:** YT views/post, likes/100; IG views/post, % viewed, saves, shares; comments/1,000; channel subs/1,000 (vidIQ, 0 credits).
5. **Decision:** keep if the variant beats control by the margin in its row (default ≥ 20 %; ≥ 30 % for a views-based rule change) **and** the median agrees with the mean (an outlier like reindeer can't win alone). Otherwise return to control.
6. **Stale data:** YT metrics in Buffer can be 1–2 days old; a read < 24 h after send is "no data".
7. **Log:** a row in §6 when a test starts and a new dated row when decided.

## 4. Subscriber conversion
0.57 (12-14) → 0.43 (12-21) → 0.49 per 1,000 (12-28); marginal 12-21 → 12-28 = 0.66. Subs 12 → 11 on 12-28 is within the daily ±2 swing (9 ↔ 12 this week) → not a signal. Target: 0.7 now, ≥ 1.0 later.
- **Follow line every 3rd video:** stopped 12-21 (E4 keep rule > 1.0 missed; marginal rate fell to 0.26). Don't spend end-card seconds on it.
- **Series tag** ("MYTH BUSTED" small corner label on frame 0 + "Myth Busted:" title prefix on Myth Busted Shorts) – gives a reason to follow; STRATEGY.md §series already prescribes it. Proposal E7.
- **Part 2 of a winner** (IG ≥ 3× median or YT ≥ 1.5× median after 48 h): reindeer qualifies on IG (13×). Needs Rasmus because of "never repeat a topic" → Forslag.
- **Comment calls:** either/or (E3) and "Type A or B" (E3b) both failed (0 comments in 6,924 views). Comments are a weak signal anyway [S12]; use end seconds for the loop and put one plain question in the caption (E8).
- **Part 2 of a winner:** turtle (IG 7× median at 7 h) now qualifies too → Forslag.
- **Pinned comment / YouTube related-video link:** not possible via free Buffer → Forslag only.
- **IG followers:** still no free reader (vidIQ IG not connected).

## 5. Search and suggested
- People type myths as questions: "do bulls hate red", "is goldfish memory 3 seconds", "do camels store water in their humps". Put the animal name in the first 3 words of the title and, where natural, the exact myth phrase.
- YT description first line = plain sentence with animal + question; 3 hashtags max on YT (#shorts + 2). IG: keyword caption first, **≤ 5 hashtags** last. [S8]
- Topic note for agents 2/3 (n = 1, not a rule): the IG outlier combined a famous character (Santa) with a myth about a known animal. Prefer "famous name + animal myth" angles when they exist (Rudolph, Nemo/clownfish, Bambi, Dumbo-style), judged as normal posts.
- Suggested/related needs viewers who watch several of our Shorts in a row → keep one lane (famous animals + myth) and a visible series tag.
- Follow-up timing: a winner's tail is longest in week 1; a part 2 within 7 days rides it (needs OK). Freshness rumour [S6] says nothing old gets pushed after ~30 days anyway.

## 6. Experiments log (append only)
| Date | ID | Hypothesis | Variant vs control | n (≥ 48 h, per variant) | Result | Decision |
|---|---|---|---|---|---|---|
| 2026-12-13 | E1 | A 24–30 s short-cut keeps more viewers (% viewed) and gets more IG reach than 32–40 s | Short-cut on odd days at 10:00 vs long videos | 1 vs 10+ (ostrich #11 judged-ish on IG; camel #14 sent 12-15, too early) | Ostrich IG 632 views, 57 % viewed vs 42–151 views, 18–32 %; YT 1,127 (in band) | Running. Decide at ≥ 6 short-cuts: ≥ 30 % more IG views/post → IG short-cuts daily (pre-approved) |
| 2026-12-14 | E2 | (a) direct-"you" / (b) myth-bust hooks raise YT like rate and views | (a)/(b) on both daily videos vs other styles | (a)/(b) judged: 2 (banana, hagfish); others judged: 4 | YT likes/100: (a)/(b) 0.86 avg vs others 0.70 avg (tardigrade 1.00, koala quiz 1.44 early). Views/post: (a)/(b) 1,155 vs others 1,083 – same band | Running, too early. Keep if likes/100 ≥ 0.9 and views ≥ others after ≥ 6 |
| 2026-12-13 | E3 | A spoken + on-screen 2-option question gets comments | Either/or question (from #11) vs no question (#1–10) | 1 with data (ostrich YT); #12–15 too early | 1 comment / 1,127 views vs 0 on 22 earlier posts | Running. Keep if ≥ 1 comment per 1,000 views after 10 posts; else test "type A or B" |
| 2026-12-15 | E4 | A short follow line on every 3rd video lifts subs per view | Follow line every 3rd video vs none | 0 | Baseline 0.57 subs / 1,000 YT views | Running. Keep if > 1.0 subs / 1,000 by 2026-12-21 |
| 2026-12-19 | E2 | (decided, per ANALYTICS 12-19/12-20) | (a)/(b) vs other hooks | 7 vs 6 | 1,137 vs 1,057 YT views/post (median 1,153 vs 1,008); 1.07 vs 0.80 likes/100 | **Keep** (a)/(b) on every video |
| 2026-12-21 | E1 | (update) | Short-cut vs long, IG primary | IG 2 vs 12; YT 2 vs 11 | IG 412 vs 245 mean, 412 vs 120.5 median (camel alone 1.6×); % viewed 43–57 vs 18–49. YT 1,112 vs 1,099 | Running, too early (n = 2). Bull #19 judged 12-23 |
| 2026-12-21 | E3 | (decided) | Either/or question | 14 judged posts (7 YT, 7 IG) | 3 comments / 9,581 views = 0.31 per 1,000 (target 1.0) | **Stop as is** → E3b: direct "Type A or B 👇" call, both options one word |
| 2026-12-21 | E4 | (decided) | Follow line every 3rd video | 1 week | Subs 5 → 7; 0.43 per 1,000 (marginal 0.26) vs target > 1.0 | **Stop**, back to control (no follow line) |
| 2026-12-21 | E5 | Extra IG-only short-cut reels add IG reach without hurting main reels and finish E1 faster | 1 IG-only short-cut at 10:00 on even dates + YT skip day vs current 1 reel/day | proposed | – | Proposed (rule: IG short-cut share). Keep if extras ≥ 100 views/post median and main-reel median ≥ 100 |
| 2026-12-21 | E6 | Staying inside Instagram's 5-hashtag cap avoids ignored/penalised tags | IG ≤ 5 hashtags (animal + 4 topic) vs 7 | proposed | – | Proposed (caption rule, platform compliance) |
| 2026-12-21 | E7 | A visible "MYTH BUSTED" series tag lifts subs per 1,000 views | Corner tag + title prefix on Myth Busted Shorts vs untagged | proposed | – | Proposed (no adjustable rule). Keep if channel subs/1,000 over 7 days ≥ 0.7 vs 0.43 baseline |
| 2026-12-28 | E3b | (decided) | "Type A or B" spoken + on screen + caption | 6 posts (#20–#25), 12 platform posts | 0 comments / 6,924 views (0.00 per 1,000) vs 0.18 before | **Stop** → E8 |
| 2026-12-28 | E1 | (pre-read for 12-29 decision) | Short-cut vs long, IG primary | IG 6 (polar bear @ 31 h) vs 8 | Median 239 vs 156.5 (+53 %); mean 288 vs 351 (reindeer; turtle long 1,185 @ 7 h will widen it). YT 1,006 vs 1,092 median | Median and mean disagree (§3.5) → **no switch to daily short-cut**; keep odd/even mix; length is not the IG tail driver |
| 2026-12-28 | E6 | (decided) | IG ≤ 5 hashtags | adopted 12-21 | Compliance; IG median not lower (reels since 12-21: 146–1,185) | **Keep** |
| 2026-12-28 | E8 | Dropping the end call frees ~2 s for the loop; a caption-only question costs nothing | No spoken/on-screen "Type A or B"; caption line 1 = plain question about the payoff; script ends on the loop line | proposed (week's adjustable rule: caption) | – | Keep if comments ≥ 0.3 per 1,000 and IG % viewed / YT views not lower after 6 posts; else drop questions entirely |
| 2026-12-28 | E9 | Childhood/cartoon myths about famous animals drive the IG tail | Agent 3 picks a "myth people learned as kids" topic on ≥ 4 of 7 days vs other myths | proposed (topic choice, no rule change) | Prior: reindeer 1,597, turtle 1,185, ostrich 632 vs median 164.5 | Keep if cartoon-myth reels ≥ 1.5× IG median (median, ≥ 4 posts ≥ 48 h) and YT ≥ 950 |
| 2026-12-28 | E7 | (re-proposed) Corner "MYTH BUSTED" tag lifts subs | Small frame-0 corner label, no title prefix (protects search) | proposed | Baseline 0.66 subs / 1,000 marginal | Keep if 7-day marginal ≥ 0.8 |

## Forslag (kræver dit valg)
- "Part 2" follow-ups to winners as an exception to "never repeat a topic": turtle (IG 1,185 @ 7 h) and reindeer qualify.
- Use YouTube Studio's Shorts series (seasons) for a "Myth Busted" season and set the "related video" link on new Shorts (manual, ~10 s each). [S10][S11]
- Extra Instagram-only reels in the 2 unused daily IG slots (more cartoon-myth shots on goal; changes N, which Rasmus fixed).
- Weekly paste of YouTube Studio "viewed vs swiped away" into agents/inbox/; connect Instagram in vidIQ for follower counts.
- Delete the duplicate wombat upload in YouTube Studio.
