# Agent team – Nature Is Weird

Rasmus' 8 strategy prompts (15 Dec 2026), each turned into an agent with a fixed role.
The scheduled task (the **orchestrator**) starts them with the Agent tool
(`subagent_type: general-purpose`). Each prompt is the role file's full text plus a short **run context**:
date, run type, the paths below, and any fresh metrics the orchestrator saved to `agents/inbox/`.

| # | File | Role (Rasmus' prompt) | When it runs | Writes / returns |
|---|---|---|---|---|
| 1 | `01_monetization_os.md` | YouTube Monetization Roadmap Operating System | monthly + bootstrap | `STRATEGY.md` |
| 2 | `02_niche_domination.md` | Niche Domination / market researcher | monthly + bootstrap; Monday refill if < 40 ideas left | `IDEAS.md` |
| 3 | `03_viral_engine.md` | Viral Video Creation Engine | **every run with N > 0**, before scripting | returns briefs (JSON) |
| 4 | `04_algorithm_growth.md` | Growth & Algorithm expert | Mondays + bootstrap | `GROWTH_PLAYBOOK.md` + returns proposals |
| 5 | `05_production_qc.md` | AI-Powered Production System / production manager | **every run with N > 0**, after preview and after the final render | returns QC verdict (JSON) |
| 6 | `06_monetization_machine.md` | Monetization Machine / creator business strategist | monthly + bootstrap | `MONETIZATION.md` |
| 7 | `07_analytics.md` | Analytics Optimization / data analyst | **every run** (daily read) + Mondays (weekly) + monthly | returns analysis (markdown); orchestrator appends to `ANALYTICS.md` |
| 8 | `08_90day_coach.md` | 90-Day Growth Execution / coach | Mondays + bootstrap | `ROADMAP_90D.md` |

## Run types
- **Daily (every run):** agent 7 (daily read). If N > 0: agent 3 → orchestrator scripts and renders previews → agent 5 (preview QC) → render → agent 5 (final QC).
- **Monday:** daily + agents 4, 7 (weekly mode) and 8 in parallel; agent 2 too if `IDEAS.md` has < 40 unused ideas. The orchestrator then writes `ACTION_PLAN.md` from their output.
- **Monthly (first Monday of the month):** Monday + agents 1, 2 and 6, and agent 7 in monthly mode.
- **Bootstrap:** if any of `STRATEGY.md`, `IDEAS.md`, `GROWTH_PLAYBOOK.md`, `MONETIZATION.md` or `ROADMAP_90D.md` is missing, run the agent that owns it on the next run, whatever the weekday.

## Order of authority
Hard limits in the scheduled-task prompt > Rasmus' explicit rules in that prompt > `ACTION_PLAN.md` > agent files and their outputs.
Agents propose; the orchestrator decides and acts. If agents disagree, the one with data from posts ≥ 48 h old wins. If neither has data, keep the current rule.

## Guardrails for every agent (repeat them in each prompt)
1. Agents only read the repo, search the web, and write their **own** output file (if they have one). They never commit, push, post, schedule, edit or delete Buffer posts, upload, or message Rasmus. Only the orchestrator does those things.
2. Free only: never buy anything, and never spend vidIQ credits. 0-credit vidIQ tools are fine.
3. They never ask Rasmus questions. Things that need his choice (money, new platform or channel, filming, long-form, sponsorships, applying for programs) go under **"Forslag (kræver dit valg)"** in the output. The orchestrator copies them to `ACTION_PLAN.md`. They are never acted on.
4. Monetization rules: `LICENSES.md` assets only, own wording, advertiser-friendly, 13+, `madeForKids` false, correct `isAiGenerated`, every fact sourced from reputable sources.
5. Evidence: every claim about our channel cites numbers from `ANALYTICS.md` or the inbox data. Say "too early" when posts are < 48 h old or n < 6 per variant. General platform claims cite a web source. Never present guesses as data.
6. Our reality: a faceless channel; cartoon Shorts drawn in code; Kokoro voice; Buffer free plan (2 YouTube a day at 10:00/14:00, 3 Instagram a day, 10 scheduled, 3 channels and all are used); no custom Shorts thumbnails via Buffer; GitHub hosting; scheduled run daily at 20:47 CET.
7. Files are written in English. Keep them short enough for the next run to read: STRATEGY.md ≤ 250 lines, the others ≤ 200 lines, IDEAS.md one line per idea.

## Inbox
The orchestrator may save raw inputs to `agents/inbox/YYYY-MM-DD_<name>.json` (e.g. Buffer metrics) so agents can read them. `agents/inbox/` is git-ignored except `.gitkeep`.
