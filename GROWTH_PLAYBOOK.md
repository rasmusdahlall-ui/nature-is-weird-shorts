# Growth playbook – Nature Is Weird
Owner: agent 4 (Growth & Algorithm). Written 2026-12-15 (bootstrap). Rewritten each Monday; the Experiments log is append-only.
Channel data: ANALYTICS.md (last read 2026-12-14). Channel is 7 days old, 15 videos, 5 YouTube subscribers, 8,741 views.

## 1. How Shorts and Reels distribution works
Sources: [S1] OutlierKit "YouTube Shorts algorithm in YouTube's words" (quotes Todd Sherman, Shorts product lead, Creator Insider Q&A 2023-08-23; YouTube Help/blog posts incl. 2026-08-19 and 2026-10-01; read 2026-12-15). [S2] vidIQ blog "How does the YouTube Shorts algorithm work" (updated 2026-10-09, reviewed 2026-12-02). [S3] PPC Land on the TeamYouTube originality post (2026-10-01). [S4] SocialPilot "Instagram Reels algorithm" (Sept 2026, quotes Adam Mosseri Jan 2025). [S5] TechCrunch 2023-08-25 (Shorts Q&A).

**YouTube Shorts**
- The feed shows a new Short to a small seed audience first; reach grows or stops based on how that audience reacts. "The audience is the algorithm." (Sherman, [S1][S5])
- The first signal is **viewed vs swiped away** ("How many chose to view" in Studio > Shorts analytics). A weak first second = swipe = no expansion. [S1][S2]
- After that: how much of the Short is watched (avg % viewed, >100 % = loops/rewatches) and engagement (likes, comments, shares, subs). YouTube has **not** published weights; any "X matters 3× more" claim is rumour. [S1]
- Since 2025-03-31 every start or replay counts as a view; only **engaged views** count for YPP and revenue (YouTube blog, restated 2026-08-19). Loops therefore inflate views, not YPP progress. [S1][S2]
- CTR and impressions (long-form metrics) matter little on the Shorts feed: there is no thumbnail click. Title/metadata matter mainly for Search and the related/browse surfaces. [S2]
- No daily posting threshold unlocks extra reach; no ideal length; hashtags optional; "time of day doesn't matter" (Sherman). [S1] **Our data disagrees on time** (see §2) – our data wins.
- Deleting and re-posting can be treated as spam. [S1] Our wombat duplicate got 0 views (ANALYTICS 12-10).
- From 2026-10-01 YouTube prioritises original content and cuts reach for re-uploads/aggregators. Code-drawn, own-script Shorts are original; never re-upload. [S3]
- Third-party research (Nate Black via vidIQ, 35B views): channels steady-grow after ~200 Shorts. Correlation only. [S2]

**Instagram Reels**
- Mosseri's stated top signals (Jan 2025): watch time/completion, likes per reach, **sends per reach** (DM shares) – sends matter most for reaching non-followers. The "sends = 3–5× likes" figure is unsourced → rumour. [S4]
- Original-content penalty (expanded Apr 2026): reposted/aggregated content loses non-follower reach. [S4]
- Non-follower recommendations are capped at 3 min; keyword-rich captions now beat hashtag stacks. [S4]
- Trial Reels (test on non-followers first) need ≥ 1,000 followers and the app, so they're not available to us. [S4]

**What this means for us:** our YouTube Shorts all land in a flat band of 890–1,250 views (ANALYTICS weekly 12-14). That looks like **every Short gets its seed test and none expands**. The lever is the seed audience's viewed-vs-swiped and % viewed, not volume.

## 2. Our levers mapped to the metrics
| Lever | Metric it moves | Our evidence (ANALYTICS.md) | Current rule |
|---|---|---|---|
| Slot / send time | YT reach (does the seed test run at all) | 6/6 judged daytime Shorts 890–1,235 views (8/8 incl. early reads); 3/3 evening ≤ 3 | 10:00 + 14:00 only, never evening |
| Frame 0 (big subject + hook text) | Viewed vs swiped | IG avg watch 11.2–14.5 s on frame-0 videos #10–13 vs 6.9–12.4 s before | Keep |
| Hook style | Swipe, likes | YT likes/100: myth-bust banana 0.90, "you" hagfish 0.82, tardigrade 1.00, koala quiz 1.44 (early); wombat/otter 0.49–0.50 | (a)/(b) on both videos (E2) |
| Length / short-cut | % viewed, loops | Ostrich 25.6 s: IG 632 views, 57 % viewed vs 42–151 views, 18–32 % for 32–40 s (n = 1) | Odd days, 10:00 (E1) |
| Loop ending | % viewed > 100 %, views | Not tested | – |
| Either/or question | Comments | First comment on #11 (ostrich YT); 0 on the 22 posts before | All videos since #11 (E3) |
| Title | Search, browse | Not measurable with Buffer (no traffic sources) | Myth/claim + emoji + #shorts |
| Caption / hashtags | IG reach, sends | IG shares 0 on every reel so far | IG caption ends with question |
| Follow line | Subs per 1,000 views | 0.57 subs / 1,000 views baseline | Every 3rd video (E4) |
| Cadence | Total reach | Fixed by Buffer free: 2 YT + up to 3 IG a day | No change possible |

**Blind spot:** Buffer gives YouTube views/likes/comments only – no viewed-vs-swiped, no avg view duration, no traffic sources. We judge the hook by proxies (YT likes/100, IG avg watch). See Forslag.

## 3. Testing method
1. **One variable at a time.** A video can be in several running tests only if each test's variable is split independently of the others (e.g. length by day parity, hook by topic fit). Never change two levers on the same slot in the same week.
2. **Sample:** ≥ 6 posts per variant, each ≥ 48 h old at the metrics read. Fewer = "too early", no decision.
3. **Same slot mix:** each variant needs posts in both 10:00 and 14:00, or the comparison is per slot. No evening posts ever count.
4. **Metrics:** YT views/post and likes/100 views; IG views/post, % viewed (avg watch / length), shares, saves; comments/1,000 views; subs/1,000 YT views (vidIQ user_channels, 0 credits).
5. **Decision rule:** keep the variant if it beats the control by the margin set in its row (default ≥ 20 % on the primary metric, ≥ 30 % for a rule change on views) and the median agrees with the mean (one outlier can't win a test). Otherwise stop and return to control.
6. **Stale data:** YouTube metrics in Buffer can be 1–2 days old; a post read < 24 h after send is "no data", never a flop.
7. **Log it:** one row per test in §6 when it starts, and a new dated row when it is decided. Max one adjustable-rule change per week (ACTION_PLAN rules).

## 4. Subscriber conversion
Baseline: 5 subs on 8,741 views = 0.57 per 1,000 (ANALYTICS weekly 12-14). Shorts viewers subscribe when they expect more of the same.
- **Follow line every 3rd video** (running, E4): "Follow for more weird nature", ≤ 1 s, after the either/or question, never instead of it.
- **Series name in title and on frame 0** for a repeatable format, e.g. "Animal myths #1, #2 …" – gives viewers a reason to follow. Test only after E2 ends (it would change the hook text).
- **Part 2 of a winner:** when a Short beats the band (YT ≥ 1.5× median of the last 10, or IG ≥ 3× median), make a follow-up on a related fact of the same animal within 7 days, titled "…part 2". Conflicts with "never repeat a topic" in README → needs Rasmus (Forslag).
- **Either/or question** builds comments, which seeds the next viewer's reason to stay; reply to comments is the orchestrator's job only if Rasmus allows.
- **Pinned comment / first comment:** only if Buffer's free plan supports it for that channel. Not verified – the orchestrator can check the `create_post` schema; do not pay for it.
- **YouTube "related video" link** on each Short (points to the best Short): only settable in YouTube Studio/app, not Buffer → Forslag.

## 5. Search and suggested
- Shorts show up in YouTube Search; Search reads the title, description and spoken words. People type questions and myths, not claims: "do camels store water in their humps", "are bananas berries", "how do owls turn their heads", "is goldfish memory 3 seconds".
- **Title rule of thumb:** put the searched animal name in the first 3 words and, where natural, the exact myth phrase people type (our #14 "Camel humps don't hold water" and #15 "How owls turn their heads 270°" already do this). Keep the myth/"you" angle for the feed.
- Description: first line = one plain sentence with the animal name + the question it answers; 2–3 hashtags max (#shorts, #animal, #nature). IG: keyword caption first, hashtags last ([S4]).
- Suggested/related: comes from viewers who watch several of our Shorts in a row → a consistent lane (well-known animals + myth) helps, which ACTION_PLAN action 2 already enforces.
- **Follow-up timing:** a winner's search/related tail is longest in its first 1–2 weeks; a follow-up within 7 days can ride it (needs Rasmus' OK, §4).
- Search traffic share can't be measured with our tools; treat title tests as low priority until we have a traffic-source read.

## 6. Experiments log (append only)
| Date | ID | Hypothesis | Variant vs control | n (≥ 48 h, per variant) | Result | Decision |
|---|---|---|---|---|---|---|
| 2026-12-13 | E1 | A 24–30 s short-cut keeps more viewers (% viewed) and gets more IG reach than 32–40 s | Short-cut on odd days at 10:00 vs long videos | 1 vs 10+ (ostrich #11 judged-ish on IG; camel #14 sent 12-15, too early) | Ostrich IG 632 views, 57 % viewed vs 42–151 views, 18–32 %; YT 1,127 (in band) | Running. Decide at ≥ 6 short-cuts: ≥ 30 % more IG views/post → IG short-cuts daily (pre-approved) |
| 2026-12-14 | E2 | (a) direct-"you" / (b) myth-bust hooks raise YT like rate and views | (a)/(b) on both daily videos vs other styles | (a)/(b) judged: 2 (banana, hagfish); others judged: 4 | YT likes/100: (a)/(b) 0.86 avg vs others 0.70 avg (tardigrade 1.00, koala quiz 1.44 early). Views/post: (a)/(b) 1,155 vs others 1,083 – same band | Running, too early. Keep if likes/100 ≥ 0.9 and views ≥ others after ≥ 6 |
| 2026-12-13 | E3 | A spoken + on-screen 2-option question gets comments | Either/or question (from #11) vs no question (#1–10) | 1 with data (ostrich YT); #12–15 too early | 1 comment / 1,127 views vs 0 on 22 earlier posts | Running. Keep if ≥ 1 comment per 1,000 views after 10 posts; else test "type A or B" |
| 2026-12-15 | E4 | A short follow line on every 3rd video lifts subs per view | Follow line every 3rd video vs none | 0 | Baseline 0.57 subs / 1,000 YT views | Running. Keep if > 1.0 subs / 1,000 by 2026-12-21 |

## Forslag (kræver dit valg)
- Weekly 2-minute read of YouTube Studio > Shorts "viewed vs swiped away" for the last 7 days, pasted into `agents/inbox/` – the one metric YouTube says drives expansion, and we can't read it via Buffer.
- Allow "part 2" follow-ups to winners (an exception to "never repeat a topic").
- Set the YouTube "related video" link on new Shorts in YouTube Studio (manual, 10 s per Short) to the best Short.
- Delete the duplicate wombat upload in YouTube Studio (re-uploads/duplicates can read as spam).
