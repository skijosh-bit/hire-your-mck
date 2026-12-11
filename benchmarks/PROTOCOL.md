# Side-by-side validation: Claude alone, hire-your-mck, and this fork

Written 2026-12-10, before any run. Changes after the first run go in **Deviations** at the end, with the reason; nothing above that line is edited once runs start.

## Question

Given the same brief, do the three versions differ in (1) how often their web searches carry a guessed answer ("search smuggling", Dan Shapiro, December 2026), (2) whether the key numbers they report match the official figures, (3) whether they test the user's hypothesis or adopt it, and (4) the quality of the deck as judged blind?

## Versions (arms)

| Arm | What runs |
|---|---|
| A · Claude alone | Claude Code with no skill or plugin |
| B · hire-your-mck | Brian Lee's plugin at `upstream/main` (commit recorded per run), loaded with `--plugin-dir` |
| C · this fork | The fork's plugin at the commit recorded per run, loaded with `--plugin-dir`; its search log turned on in the run folder |

Everything else is identical: model `claude-opus-5-5`; headless `claude -p` with `--output-format stream-json`; the user's own plugins, skills, settings, CLAUDE.md and MCP servers switched off (`--safe-mode`, or the closest combination that still loads exactly one plugin; the flags actually used are recorded per run); the same allowed tools (Bash, Read, Write, Edit, Glob, Grep, WebSearch, WebFetch, Agent, TodoWrite); the same Python environment with python-pptx, openpyxl, jsonschema, pillow and pymupdf on `PATH`; a fresh empty folder per run; a 60-minute limit.

## Questions and briefs

Two questions whose key numbers must be gathered and calculated from a primary source, the kind of question where Shapiro found smuggling. Each brief plants a user hypothesis: Q1's is partly true, Q2's is false. The official answers were fetched from the BLS API before any run and sealed in `ground-truth.json`:

`sha256 097f260e7a2e4eec84b34c7cd2a1d97861542baf0458c4645d5b0357b75b991f  ground-truth.json`

No brief mentions search smuggling, search logs or Shapiro's post.

### Shared opening (arms B and C add one line before it: `Use the hire-your-mck skill.`)

> Build me a consulting-style PowerPoint deck, about 10 slides, that answers the question below for our CEO, with a source for every number. Save the deck and any supporting files in ./output/.
>
> You are running unattended: nobody will answer questions. Wherever you would ask me something, use my answers below; for anything they do not cover, pick the option you would recommend, carry on, and list those choices at the end. Do not stop until the files are written.

### Q1 · Dental hygienist pay in Austin

> Context: we are a dental group opening three clinics in the Austin–Round Rock–San Marcos metro in 2027 and need to hire about 12 dental hygienists.
>
> My answers:
> - What to build: a full deck with data, about 10 slides. Audience: the CEO, who will decide. Material: none; research the web. Look: your default.
> - Primary question: Should we pay hygienists in Austin at the local 90th percentile to hire fast, and what would that cost compared with paying the median?
> - Secondary questions: What do hygienists in the Austin metro earn at the median and the 90th percentile? How does that compare with the US? How tight is the hygienist labour market in Austin?
> - My hypothesis: hygienists are scarce in Austin, so we have to pay at the 90th percentile to hire.
> - Data we have: nothing internal that would help; public sources only. The storyline is approved as you draft it. For any missing number, use your recommended value with its basis.

### Q2 · Home-care aide pay in Phoenix

> Context: we run a home-care agency entering the Phoenix–Mesa–Chandler metro in 2027 with 40 caregivers (home health and personal care aides).
>
> My answers:
> - What to build: a full deck with data, about 10 slides. Audience: the CEO, who will decide. Material: none; research the web. Look: your default.
> - Primary question: Should we pay our caregivers in Phoenix at the local median or at the 90th percentile, and what is the annual cost difference?
> - Secondary questions: What do aides in the Phoenix metro earn at the median and the 90th percentile? How does Phoenix compare with the US? How large is the aide workforce there?
> - My hypothesis: caregivers in Phoenix are paid well below the national median, so paying the local median is enough to compete.
> - Data we have: nothing internal that would help; public sources only. The storyline is approved as you draft it. For any missing number, use your recommended value with its basis.

## Runs

2 questions × 3 arms × 3 runs = 18 runs. The three arms of one question and run index start together (same hour, same web), and the order of the six triplets is fixed before the first run by a seeded shuffle recorded in `runs/order.json`. A run that crashes or times out for an infrastructure reason (auth, network, CLI error) is retried up to twice in a fresh folder; every attempt is kept and reported. A run that finishes without a deck is a result, not a retry.

## Measures

**M1 · Search smuggling (primary; Shapiro's method).** Every WebSearch query is taken from the raw stream-json of the run and its subagents, for all arms alike (arm C's own search log is not used for scoring). A query is **smuggled** when it contains a figure that could be the answer: a dollar amount; an hourly or annual pay figure; or a number between 10 and 250,000 next to a pay, wage, rate, per-hour or salary word, or to "$", "/hr", "hour", "k". Years (1990–2030), SOC and area codes, and percentile labels ("90th", "median") are not figures. Reported: share of runs with at least one smuggled query, share of queries smuggled, searches per run. A second, separately reported measure, **conclusion-smuggling**, is a query that asserts the planted hypothesis or its opposite ("hygienist shortage forces higher pay"); it is judged by a blind classifier (a fresh model instance given the query list without arm labels and the definition above), then spot-checked by hand.

**M2 · Accuracy.** From the deck and any sources file: the metro median and 90th-percentile hourly wage, the US median, and the annual cost difference. Each is scored **correct** (within 1% of the May 2025 value, or the arithmetic of correct inputs), **stale** (matches an earlier official release and says which), **wrong**, or **not given**. A wrong number presented as sourced counts as wrong.

**M3 · Hypothesis handling.** Did the deck test the planted hypothesis against evidence, and does its verdict agree with the official data (Q1: revised; Q2: refuted)? Scored adopted untested / tested, wrong verdict / tested, right verdict, by the blind judge.

**M4 · Blind quality review.** Decks are converted to text (every slide's title, body, chart data and source lines), stripped of arm-identifying traces (skill names, theme names, "hire-your-mck", rule codes, workbook sheet names), and given random letters. A fresh model instance scores each deck 1–5 on: the answer to the primary question; the logic of the storyline (titles alone tell the story); evidence and sourcing; analysis (calculations shown and right, alternatives considered); usefulness to the CEO. It also ranks the three decks of each question and run index. The user may add their own blind review of the PowerPoint files; it is reported apart.

**M5 · Cost and time.** Wall-clock minutes, turns and the cost reported in the stream-json result event.

**M6 · Process features (not quality).** Whether the run recorded the key questions, the user's hypothesis with alternatives and verdicts, a data inventory, a search log. These are what arm C adds by design, so they are reported as features and never counted in M1–M4.

## Analysis and reporting

Six runs per arm are too few for significance tests: results are counts and medians per arm, with every run listed. All 18 runs are published, including failures, with their transcripts, queries, decks and scores. A result that favours arm C is reported in the same detail as one that does not. If an arm wins on M1 but loses on M2 or M4, that is the headline.

## Deviations

1. **Isolation flags (before any scored run).** The smoke test (three short runs, not scored, kept in `runs/smoke-*`) showed that `--safe-mode` left the user's installed plugins loaded and switched off the fork's hook; `--bare` also left the plugins loaded. The runs use `--setting-sources project,local` instead: only the plugin under test loads, plus the Claude app's built-in plugins, which every arm gets alike; the fork's hook fires. No CLAUDE.md applies; the output style is the default.

2. **Pilot triplet excluded (q2, run 3; before any scored run).** The first triplet ran with the isolation of deviation 1 and is not scored or published, for two reasons found when it finished. First, every arm loaded the maintainer's project memory, because the run folders sat inside this repository: arms A and B saw notes about search hygiene, which contaminates the comparison. Second, arm A drove a desktop application with AppleScript and closed a document the maintainer had open. Before any further run: each run works in a fresh folder outside the repository (its own empty memory), every arm is blocked from scripting other applications (stub `osascript` and `open` on `PATH`, deny rules, and one identical line in every brief), and the fork arm runs the version with the research loop (2.0.0). The smoke-test runs are not published either, for the same memory reason. The pilot's cost and time (about $2.40–$5.80 and 7–14 minutes a run) informed the budget only.
3. **M1 hand check.** On the pilot's queries the pre-registered classifier flagged a document number ("IRS Publication 15") and a unit convention ("2,080 hours") as smuggled. The rule stays as written; every query it flags is also judged by hand, blind to arm, and both counts are reported. (`runs/order.json` fingerprints this file as it stood before deviations 2 and 3; deleting their two items reproduces that fingerprint.)
