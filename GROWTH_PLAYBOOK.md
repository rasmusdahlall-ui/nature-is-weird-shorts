# Growth playbook – Nature Is Weird
Owner: agent 4 (Growth & Algorithm). Rewritten 2026-12-21 (weekly run; first version 2026-12-15). The Experiments log (§6) is append-only.
Channel data: agents/inbox/2026-12-21_metrics.json (Buffer: YT metrics last refreshed 12-20 16:31 UTC = stale; IG 12-21 16:18 UTC) + ANALYTICS.md 12-14 → 12-20. vidIQ user_channels (0 credits, 12-21): **7 subscribers, 16,294 views, 19 videos**.

## 1. How Shorts and Reels distribution works
Sources: [S1] OutlierKit "YouTube Shorts algorithm in YouTube's words" (Todd Sherman, Shorts lead, Creator Insider 2023-08-23; YouTube posts 2026-08-19, 2026-10-01; read 12-15). [S2] vidIQ blog "How does the YouTube Shorts algorithm work" (updated 2026-10-09). [S3] PPC Land on the TeamYouTube originality post (2026-10-01). [S4] SocialPilot "Instagram Reels algorithm" (Sept 2026). [S6] Search Engine Journal, "YouTube Shorts algorithm may now favor fresh over evergreen" (2025-12-05). [S7] Keywords Everywhere "Instagram algorithm updates: confirmed changes and debunks" (read 2026-12-21). [S8] Social Media Today / BetaNews "Instagram limits hashtags to five per post" (2025-12-19). [S9] Buffer "How often to post on Instagram", 2.1M posts (2025-08-13).

**YouTube Shorts**
- A new Short goes to a small seed audience; reach grows only if that audience chooses to view and keeps watching. "The audience is the algorithm." [S1]
- First gate: **viewed vs swiped away**. Then avg % viewed (> 100 % = loops) and engagement (likes, comments, shares, subs). No weights are published; any "X counts 3×" claim is rumour. [S1][S2]
- Every start/replay is a view since 2025-03-31; only engaged views count for YPP. [S1]
- CTR/impressions matter little on the Shorts feed (no thumbnail click); title/metadata matter for Search and related surfaces. [S2]
- No posting-count threshold, no ideal length, hashtags optional; "time of day doesn't matter" (Sherman). [S1] Our data: time inside 10–16 CET doesn't matter; after 17:00 it did (§2).
- Re-uploads and duplicates lose reach (originality push from 2026-10-01). [S1][S3]
- Shorts older than ~28–30 days may be shown less (fresh-over-evergreen). **Rumour/working theory** (Mario Joos, unconfirmed by YouTube). [S6] Our Shorts settle by day 2 anyway.

**Instagram Reels**
- Mosseri's top signals (Jan 2025): watch time, likes per reach, **sends per reach** (sends weigh most for non-followers). The "sends = 3–5× likes" multiplier is debunked. [S4][S7]
- Since Oct 2026 Instagram ranks **sequences** of Reels, not each Reel alone; ~45 % of recommended Reels are < 1 day old (Meta Q3 call, 2026-10-21). Fresh posts are favoured. [S7]
- **Max 5 hashtags per post/Reel** since Dec 2025; hashtags signal topic, they don't boost reach. [S7][S8] Our IG captions use 7 → see proposal.
- From 2026-12-02 unlabeled *realistic* AI content is blocked from recommendations. Our code-drawn cartoons are not realistic; keep the AI-voice disclosure correct anyway. [S7]
- Reposted content without material edits loses recommendations (Apr 2026). [S7]
- More posts per week → higher reach per post and faster follower growth (feed data, Reels not split out; 10+/week ≈ +24 % reach per post vs 1–2). [S9] No sign that extra posts cannibalise.
- Trial Reels need ≥ 1,000 followers → not available to us. [S4]

**What this means for us:** YouTube gives every daytime Short its seed test and nothing expands (13 judged: 906–1,260 views, median 1,121). Instagram is the opposite: low floor (median ~120) but a fat tail (reindeer 1,570). YouTube = protect the floor and fix the hook; Instagram = more shots on goal.

## 2. Our levers mapped to the metrics
| Lever | Metric it moves | Our evidence (inbox 12-21 / ANALYTICS) | Current rule |
|---|---|---|---|
| Slot / send time | YT seed test runs at all | 10:0x CET n = 6 mean 1,091; 14:00–16:06 n = 7 mean 1,081; banana 16:06 = 1,221; ≥ 18:00 n = 3 ≤ 5 views | YT 09–16 only, drifting +15 min/day (1/24 h cap) |
| Frame 0 + hook | Viewed vs swiped | Hook test kept 12-19: "you"/myth n = 7 1,137 YT views, 1.07 likes/100 vs others n = 6 1,057, 0.80 | (a)/(b) on every video |
| Length / short-cut | % viewed, IG reach | IG short-cuts (n = 2 judged) 632 / 193 views, 57 / 43 % viewed vs 12 long reels median 120.5, 18–49 %. YT: 1,260 / 964 vs long median 1,121 (no effect). Bull 26.9 s IG 18.0 s avg = 67 % at 3 h (too early) | Odd dates short-cut (E1) |
| Topic angle | IG reach, sends | Reindeer (Santa + myth) IG 1,570 at 51 h = 13× median, 5 saves, 1 share, 1 comment; poinsettia (Christmas, no character) 157 at 27 h; YT reindeer 1,018 (in band) | Well-known animals + myth |
| Either/or question | Comments | 3 comments / 9,581 judged views since #11 (0.31 per 1,000); target 1.0 → failed | Switch wording (E3b) |
| Follow line | Subs / 1,000 views | 0.43 per 1,000 (7 / 16,294); since 12-14 +2 subs on +7,553 views = 0.26 | Stopped (E4 failed) |
| Series tag | Subs, recognisability | Not tested; STRATEGY.md prescribes "MYTH BUSTED" tag | Proposal E7 |
| Caption / hashtags | IG topic match, search | IG shares 1 in 16 reels; 7 hashtags vs 5 max | Proposal E6 |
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
Baseline is falling: 0.57 (12-14) → 0.43 per 1,000 (12-21). Target in STRATEGY/ROADMAP: 0.7 now, ≥ 1.0 later.
- **Follow line every 3rd video:** stopped 12-21 (E4 keep rule > 1.0 missed; marginal rate fell to 0.26). Don't spend end-card seconds on it.
- **Series tag** ("MYTH BUSTED" small corner label on frame 0 + "Myth Busted:" title prefix on Myth Busted Shorts) – gives a reason to follow; STRATEGY.md §series already prescribes it. Proposal E7.
- **Part 2 of a winner** (IG ≥ 3× median or YT ≥ 1.5× median after 48 h): reindeer qualifies on IG (13×). Needs Rasmus because of "never repeat a topic" → Forslag.
- **Either/or question → direct comment call** ("Type RED or WAVE 👇"): E3b, pre-planned fallback.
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

## Forslag (kræver dit valg)
- Allow "part 2" follow-ups to winners as an exception to "never repeat a topic". Time-sensitive example: a reindeer part 2 (e.g. the red-nose blood-vessel fact) before 12-24, since reindeer IG = 13× the reel median.
- Weekly 2-minute read of YouTube Studio > Shorts "viewed vs swiped away" (last 7 days) pasted into `agents/inbox/` – the metric YouTube says drives expansion.
- Set the YouTube "related video" link on new Shorts in YouTube Studio (manual, 10 s per Short) to the best Short.
- Delete the duplicate wombat upload in YouTube Studio.
