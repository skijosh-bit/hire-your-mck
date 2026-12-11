# Changelog

This fork is based on [hire-your-mck](https://github.com/brianlee0113/hire-your-mck) **1.4.0** by Brian Lee (upstream commit `2b393bc`, 2026-11-30). Upstream's own history is in [`docs/feedback-log.md`](docs/feedback-log.md), rounds 1–5; this fork's rounds are 6 and 7.

## 2.0.0 · unreleased

### Changed
- **Order of work: issues → research loop → story.** Standard decks no longer approve a storyline before the data. Step 1 is an issue map and workplan (hypotheses with alternatives, what would refute each, dummy exhibits titled as questions, search plans). Checkpoint 2 approves the map. The storyline is written in Step 3 from the verdicts, and Checkpoint 3 approves it. Later steps are renumbered 4–6.
- **Deep decks:** ghost titles are questions until the data answers them. Analysis runs as the research loop, and synthesis waits until the loop stops.
- **Checkpoint 1** asks for the user's primary and secondary questions, the hypotheses they already hold, and every data source they have or could get, offering drafts to edit.

### Added
- **Research loop** (`references/loop.md`): plan, gather, test, partner review, refine, round after round. Every open hypothesis is worked each round. The loop stops on convergence (no verdict change, partner says go, no open must-fix), on the round budget (3 by default, 5 for large or deep work, extendable) or on the user's call. Rounds are recorded in `loop` and `iterations`.
- **AI partner** (`references/partner.md`): a separate agent that reviews each round. It asks "so what?", what the strongest untested alternative explanation is, whether a finding is a symptom or a cause, how each number is produced, which way cause runs, whether the comparison uses the same yardstick, what would flip the decision, whether the search was fair, and whether the loop is converging. It returns must-fix, should-fix and park items and a go or not-yet. Deep decks use a two-reviewer panel (evidence and decision).
- **Search hygiene** (`references/research-hygiene.md`), after Dan Shapiro's [search smuggling](https://www.danshapiro.com/blog/2026/12/search-smuggling/):
  - `tools/spec/searchlog.py` and a plugin PostToolUse hook log every WebSearch and WebFetch.
  - Research frames fix a neutral question and the search templates before any data is pulled.
  - Second sources are found without typing in the value.
- **Intake** (`references/intake.md`): key questions, hypotheses with their origin (user, skill or framework) and verdicts, a data inventory, and the client's colours.
- **Consulting front end** for deep decks: issue identification and analysis, a framework scan, the issue analysis worksheet and a project questionnaire (Steps 0, 4 and 4b).
- **Framework library** (`references/frameworks.md`):
  - strategy frameworks, analysis tools, statistics and financial analysis, each mapped to a slide type, with its inputs, steps and pitfalls
  - chart selection for the common consulting chart names, and what is not drawn yet
- **Depth** (`meta.depth`): comprehensive (default recommendation), full or focused. A comprehensive deck keeps a main story of 30–60 slides and puts every other analysis in the appendix with no page limit; length follows the analysis, never a target. Coverage rules CV-01 to CV-04 fail a comprehensive deck that drops a data point or a hypothesis and warn on an applied framework or a compared unit left out. L-01 and L-03 follow the depth. The appendix contents page groups a long appendix by section with page ranges.
- **Competitors, not rivals** (W-01). Slides, notes and the storyline say competitor, competitors and competition; the check fails on rival, rivals or rivalry. When a slide means a subset it names it and its test ("direct competitors", "the three largest by revenue"). The skill's own text no longer uses the word: competing explanations are "alternatives".
- **Client colours** (`meta.brand`): the client's primary and accent colours over any theme, darkened only where contrast on white would be too low.
- **Workbook sheets:** Intake, Iterations and Searches.
- **Checker rules:**
  - **K-01 to K-07:** intake and front end.
  - **Q-01 to Q-06:** search hygiene.
  - **LP-01 to LP-04:** the research loop.
  - They live in `tools/spec/check_research.py`, which keeps upstream's `check.py` easy to merge.
- **Tests:** `tools/spec/test_research_rules.py` covers every new rule and the search logger.
- **Benchmark** (`benchmarks/`): a pre-registered side-by-side protocol comparing Claude alone, hire-your-mck 1.4.0 and this fork. Results are pending.

### Fixed
- The search log no longer splits when the skill turns it on inside an `output/` folder. `start` places the log in the folder the session works in, and the hook only looks upward.

### Compatibility
- Specs written for 1.4.0 still render. Under the new checker:
  - deep decks need `intake`, a search log and a loop record, or a stated reason (`intake.declined`, `research.unlogged_reason`, `loop.unrecorded_reason`);
  - full decks get warnings instead.
- The example decks carry those reasons, and their checker results are unchanged from 1.4.0.
