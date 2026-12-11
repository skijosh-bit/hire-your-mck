# hire-your-mck

**A consultant's storyline with an investor's scepticism.** Built on an ex-McKinsey consultant's deck engine, extended by a former strategy consultant at Cicero, an MGT Company, now in private equity.

> **This is a fork** of [Brian Lee's hire-your-mck](https://github.com/brianlee0113/hire-your-mck) 1.4.0, which does the hard part: the storyline grammar, the slide types, the renderer and a source for every number. The fork changes how the analysis is done before any slide is written. See [What's different from hire-your-mck](#whats-different-from-hire-your-mck) and the [changelog](CHANGELOG.md).
>
> **Why:** AI research agents often search for the answer they have already guessed, so every source agrees and every citation checks out. In Dan Shapiro's test, more than half of 1,075 runs did it, and more "thinking" made it worse. Checking citations cannot catch it; checking the searches can. [What the research found ↓](#what-the-research-found)

A Claude Skill that turns your research, or just the decision you need to make, into a
McKinsey-style deck: a storyline that holds together, an action title on every slide,
editable PowerPoint charts, and a source for every number. It maps the issues and hypotheses first, tests them
round by round with an AI partner reviewing each round, writes the story from what the research found,
and hands you two files: the deck, and a separate Excel workbook that tracks every source, one sheet per slide.

![From a short brief to a storyline to a finished deck with its source workbook](docs/readme/demo.gif)

<sub>Every slide on this page comes from one real example: a fictional company, <a href="renderer/examples/cobalt-ledger.json">Cobalt Ledger</a>, deciding whether to launch AI for its small-business customers, built entirely from public data (US Census Bureau, Federal Reserve, Stanford GSB, company press releases). The animation above still shows the original skill's order (storyline before data); it is being re-recorded.</sub>

## What's different from hire-your-mck

Everything that makes the original good is kept: the storyline grammar (governing thought, executive summary, action titles), the 30+ slide types, the native PowerPoint renderer, the source workbook, and every one of its checks. What changes is the work before the slides.

| | hire-your-mck 1.4.0 | This fork |
|---|---|---|
| **Order of work** | Brief → storyline (governing thought, action titles) → you approve the storyline → find the data | Brief → issue map and workplan → you approve the map → research loop → storyline written from the verdicts → you approve the storyline |
| **Iteration** | One pass of data collection | A **research loop**: every open hypothesis gets researched, given a verdict (confirmed, revised, refuted, inconclusive) and a confidence level, then reviewed; it repeats until the answer stops moving or the round budget is spent |
| **Review** | One decision audit at the end | An **AI partner** reviews every round as a separate agent ("so what?", strongest untested alternative, symptom or cause, how is this number produced, which way does cause run, was the search fair) and returns must-fix items and a go or not-yet; deep decks get a two-reviewer panel. The decision audit stays at the end |
| **Your input** | Audience, material, look | Also your **primary and secondary questions**, the **hypotheses you already hold** (tested beside at least as many alternatives, each ending with a verdict), and **every data source you have or could get** |
| **Starting point of a deep deck** | Problem definition → issue tree | Issue identification → issue analysis → problem definition → **framework scan** → issue tree → issue analysis worksheet → workplan → **project questionnaire** |
| **Working titles** | Ghost titles are conclusions to prove | Ghost titles are **questions** until the data answers them |
| **How sources were found** | Every number checked against its source (V-01 to V-06) | Also **every search on the record** (a plugin hook logs them) and checked for [search smuggling](https://www.danshapiro.com/blog/2026/12/search-smuggling/): no guessed values or conclusions typed into the search box, the same search plan for every market compared, second sources found without the value |
| **Frameworks** | Seven-step problem solving, Zelazny's chart choice | A library of strategy frameworks (five forces, value chain, experience curve, growth-share, SWOT, pricing, marketing mix and more), analysis tools, statistics and financial analysis (ratios, ROIC, NPV, shareholder value), each mapped to a slide type |
| **Depth** | Deep decks capped at 30–60 slides | **Never cuts the analysis short.** By default a tight main story plus an appendix holding every analysis the research produced, as long as that is: every data point gathered, every hypothesis tested (refuted ones too), every unit compared. Nothing is padded to reach a page count either |
| **Look** | Seven themes | Also the **client's own colours**, darkened only where they would not read |
| **Source workbook** | Index, a sheet per slide, Calculations, Sources | Also **Intake**, **Iterations** (how the answer moved round by round) and **Searches** (every query, used or not) |
| **Checker** | About 65 rules (B, A, V, D, DA, CP …) | Those, plus **K** (intake and front end), **Q** (search hygiene) and **LP** (the research loop) |

**Compatibility.** A spec written for the original still renders. The checker now asks it for the intake, a search log and a loop record, or a stated reason why they are missing (`intake.declined`, `research.unlogged_reason`, `loop.unrecorded_reason`); the example decks carry those reasons, since they were built before these features existed.

**Is it better?** Being measured, not claimed: a pre-registered side-by-side test of Claude alone, the original skill and this fork, on questions whose answers are checkable against official data ([protocol](benchmarks/PROTOCOL.md)). Results will be published here, whichever way they come out.

## Get started

**Claude Code**

```bash
claude plugin install hire-your-mck --marketplace skijosh-bit/hire-your-mck
```

Or just ask Claude Code: *"Install github.com/skijosh-bit/hire-your-mck"*. Restart Claude Code afterwards so it picks up the skill.

**Claude.ai**: build the zip with `python tools/build_skill.py` (it lands in `dist/hire-your-mck.zip`), then **Customize → Skills → Upload a skill**. Brian's [released zip](https://github.com/brianlee0113/hire-your-mck/releases/latest/download/hire-your-mck.zip) is the original, without this fork's changes.

Then brief it. In Claude Code, start with `/hire-your-mck`:

```text
/hire-your-mck Create a deck: our CEO has to decide whether to launch an AI package for our small-business customers. Build it from public data.
```

More examples, one for each [mode](#five-ways-to-use-it):

```text
/hire-your-mck Compile analysis.md into a deck for the board: keep its numbers and conclusions.
/hire-your-mck Create a deck from the files in ./research on why our churn doubled this year, for the board.
/hire-your-mck Create a deep deck, 30–40 slides: should we enter mid-market AP automation by Q3 2027? Work it through as a problem from public data.
/hire-your-mck Create a ghost deck: should we enter the Texas home-care market? Storyline only, no data yet.
/hire-your-mck Create one slide: our three biggest cost levers, from cost-breakdown.xlsx.
```

In Claude.ai, there is no slash command: write the same brief without `/hire-your-mck` and the skill picks it up.

[More install options](#install-details)

---

## Pretty slides are easy. The logic is the hard part.

Most AI deck tools start from layouts. This one starts where a consulting team starts: with the question, the issues behind it, and the hypotheses to test.

| | |
|---|---|
| 🧭 **A storyline that holds** | One governing thought, written from what the research found, an executive summary whose items become sections, and an action title on every slide that the slide then proves. Read only the titles and you still get the argument. |
| 🧾 **A receipt for every number** | The skill researches the data for each slide (your files first, then the web) and keeps the sources in a **separate Excel workbook, one sheet per slide**: value, source, URL, a verbatim excerpt, and a live formula for anything calculated. No source? The slide shows "?" and says what data is needed. |
| 📊 **Real PowerPoint, not pictures** | Native, editable charts and text boxes. Edit a chart's data in PowerPoint and the chart redraws. |

---

## How it works: like a real engagement

You are the client and the senior partner. The skill does the work in between, with an AI partner reviewing every round of research, and stops at three checkpoints where a consulting team would check in with you. Each checkpoint is a multiple-choice question, never a blank page.

```mermaid
flowchart LR
    B([You: the brief]):::you --> C1{{Checkpoint 1<br/>Your questions, hypotheses,<br/>data, audience, look}}:::you
    C1 --> M[Issue map<br/>Hypotheses + alternatives<br/>Analyses, dummy exhibits<br/>Search plans]:::it
    M --> C2{{Checkpoint 2<br/>Approve the issue map<br/>and workplan}}:::you
    C2 --> G[Research round<br/>Gather, test,<br/>verdict per hypothesis]:::it
    G --> P{{AI partner review<br/>must fix, should fix,<br/>go or not yet}}:::it
    P -- not yet: refine --> G
    P -- converged --> S[Storyline from the verdicts<br/>Decision audit]:::it
    S --> C3{{Checkpoint 3<br/>Approve the storyline,<br/>fill any gaps}}:::you
    C3 --> Q[Build, QA against the rules<br/>Fix every failure]:::it
    Q --> R([PowerPoint deck<br/>+ source workbook]):::out
    classDef you fill:#0B1F33,color:#fff,stroke:#0B1F33
    classDef it fill:#EDF1F6,color:#0B1F33,stroke:#B9C3CE
    classDef out fill:#2E5BFF,color:#fff,stroke:#2E5BFF
```

<sub>Dark: you decide. Light: the skill does it.</sub>

**Issues first, then the research loop, then the story.** A consulting team forms hypotheses early and sketches the exhibits it expects to need, but the story the client sees is written after the analysis, and the answer is revised round by round in between: a rough one-day answer, then refined as the data comes in, with the partner challenging each round. So the skill gets your approval on the issue map and the workplan, not on a storyline. Approving a story before any data commits the research to proving it, which is when AI agents start searching for the answer they expect.

**The loop.** Each round researches every open hypothesis, gives each a verdict (confirmed, revised, refuted or inconclusive) with its confidence, and hands the round to the **AI partner**: a separate agent that does not do the research and asks what a partner asks. So what? What is the strongest alternative nobody tested? Symptom or cause? How is this number produced? Which way does cause run? Which number would flip the decision? Was the search fair? It returns must-fix items and a go or not-yet. The loop stops when nothing changed in the last round and the partner says go, or when the round budget runs out (3 by default, 5 for deep decks, and you can extend it). Between rounds you see a one-screen summary and can redirect. The workbook's **Iterations** sheet shows how the answer moved.

---

## Read only the titles: the story still holds

Each executive summary item becomes a section. Each slide title under it is a full sentence that the slide's evidence has to prove. Read down the right-hand side and you get the whole argument, one step per page.

![Executive summary items connected to the slide titles under them](docs/readme/storyline.png)

The rules behind this are written down and checked, not left to taste. The one that matters most is **the title gives the implication, not a readout of the chart**:

| | Title |
|---|---|
| ❌ Label | AI adoption by firm size |
| ❌ Readout | Firms with 1–4 employees use AI at 24.3%, against 43.6% for firms with 250 or more |
| ✅ Implication | **Small firms use AI at about half the rate of large ones, so most of our customers have yet to adopt** |

---

## Same analysis, easier to read

Give the skill a finished deck and it can rebuild it in this format ([compile mode](#five-ways-to-use-it)). Below, the same
slide from one of our benchmark cases: on the left, the deck Claude made on its own; on the right, the skill compiling
that deck. The numbers and the conclusion are the same; the right one shows them as a chart and one big number.

![The same slide made by Claude on its own and by the skill compiling that deck](docs/readme/compare.png)

---

## Every number has a receipt

![The 5.9% on the slide traced to its row in the source workbook](docs/readme/receipt.png)

Sources are managed apart from the slides, in `<deck>-sources.xlsx`:

| Sheet | What it holds |
|---|---|
| **Index** | Every slide, its title, and how many of its numbers are sourced |
| **p3, p4, …** (one per slide) | Each number on that page: value, unit, period, source, URL, verbatim excerpt, where in the source, date accessed, where it is used on the slide |
| **Calculations** | Every number the skill calculated, as a live Excel formula over the sourced cells, with its assumptions |
| **Sources** | Every source used in the deck, with publisher, URL and dates |

So a reviewer can check any page without opening the deck, and you can update a source and see what it touches. A number the skill calculated (a share, a gap, a multiple) lists its inputs and is a **live Excel formula** over those cells, so you can audit it or change an input.

**An estimate built on several inputs also shows what moves it.** A backup slide lists each driver with its value,
basis and a plausible low–high range, next to a tornado chart of the result at each end. The ranges sit in the
Calculations sheet too, so the "what if" is as traceable as the number itself.

When a number cannot be found, the skill does not guess. It asks you: a recommended value with its basis, an upload, or a wider search. Only as a last resort does the slide keep a "?" and an `ILLUSTRATIVE — DATA NEEDED` sticker.

---

## Every search is on the record

A receipt proves a number is real. It cannot prove the search behind it was fair. AI research agents often guess the answer first and then search for it, typing the guess into the search box, so every page they find agrees, every citation checks out, and the sample was rigged before anything was read. Dan Shapiro of Wharton's Generative AI Lab calls this [search smuggling](https://www.danshapiro.com/blog/2026/12/search-smuggling/), and measured it.

### What the research found

Shapiro gave 11 models from three AI labs one question whose answer has to be gathered and calculated rather than looked up: the 95th percentile of therapists' hourly rates in Seattle. He ran it 1,075 times and read all 13,248 raw search queries.

| Finding | Number |
|---|---|
| Runs that typed a guessed price into the search box | more than half |
| Share of runs that smuggled, from the lowest to the highest "thinking" setting | 32% → 79% (more thinking means more searches, and each one is another chance) |
| Did the largest models do better? | No; on average they did worse than the smallest |
| Average answer, against the 95th percentile in Medicare data | about $274, against $447: off in the direction of the guess |
| Smuggled queries when the prompt ended with "Read this first: [the post]" | 42 of 131 without it, 0 of 190 with it (a small test: 2 questions, 3 models) |

His point, in a line: checking the citations will not catch it. Every link was real and every quote matched; only the queries showed the bias. It looks like human motivated reasoning: once a stance is taken, the search serves it.

### Why a deck skill is especially exposed

A consulting-style deck skill does what triggers the problem. It forms the answer early (a governing thought, action titles written as conclusions to prove) and then researches the numbers to fill it. Its strongest checks verify citations, which is exactly the defence Shapiro showed is blind to this. Deep decks also run many searches, often in subagents: the equivalent of turning "thinking" up.

### What the skill does about it

It checks the searches, not only the sources, and it no longer commits to a story before the research (see [How it works](#how-it-works-like-a-real-engagement)):

- **A log of every search.** In Claude Code the plugin's hook records every web search and page fetch, from the main session and from subagents, once `searchlog.py start` turns it on for the deck's folder. The source workbook gets a **Searches** sheet: every query, including those whose results were not used.
- **The search plan is fixed before the data.** Each analysis gets a neutral question ("how many searches for a gym does each metro see?", not "why Raleigh lags") and search templates, run the same way for every market or segment being compared.
- **No guessed values or conclusions in the search box.** The checker fails a query that contains a number the deck reports, and warns on any other figure or on a query that repeats a slide's claim.
- **Second sources are found blind.** A number is corroborated by searching for the measure, never the value.
- **"Read this first" in every research brief.** The line Shapiro tested goes into every brief the skill gives a research subagent, with the search plan under it.
- **Measured, not assumed.** The [benchmark](benchmarks/PROTOCOL.md) uses Shapiro's own measure (the share of raw searches carrying a guessed answer) to compare Claude alone, the original skill and this fork on the same questions.

## It starts where a consulting team starts

Before any research, the skill asks for what no search can find, and says why:

- **Your questions:** the primary question and the secondary questions under it, in your words (drafts offered).
- **Your hypotheses:** what you already believe. They are tested beside alternative explanations the skill adds, never as the only ones, and each one ends confirmed, revised or refuted.
- **Your data:** every system, export, account, document and person you have, and what else you could get your hands on.
- **Your client's colours:** a deck for a client wears the client's brand colours, darkened only where they would not read.

A deep deck then runs the full front end: issue identification, issue analysis, the problem definition worksheet, a framework scan, the issue tree, the issue analysis worksheet and workplan, and a project questionnaire for the data still missing. A framework library ([`frameworks.md`](skill/references/frameworks.md)) covers strategy frameworks (five forces, value chain, experience curve, growth-share matrix, SWOT, pricing, the marketing mix and more), analysis tools, statistics and financial analysis (ratios, ROIC, NPV, shareholder value), each mapped to the slide type that shows it.

---

## Five ways to use it

| Mode | You give it | You get |
|---|---|---|
| **Compile / Restyle** | A finished analysis: a memo, a draft deck, or a deck Claude already made | The same numbers and conclusions as a deck in this format, every number sourced, anything it cannot trace flagged |
| **Full deck** | Research, files, or "search the web" | Every slide filled, every number sourced |
| **Deep deck** (30–60 slides) | A decision to work through, plus research or "search the web" | The seven-step problem-solving process: problem statement, issue tree you approve, a section per branch with its own lead slide, an appendix, every number sourced and re-checked against its page |
| **Storyline only** (ghost deck) | The decision and a few lines of context | The real exhibit on each slide with "?" values, the takeaway each slide must prove, and the data to find |
| **Single slide** | One message, or research for one slide | One finished slide |

![The same slide as a ghost deck and as a full deck](docs/readme/modes.png)

A storyline-only deck turns into a full deck later: same spec, fill in the data. If you do not name a mode, the skill recommends one from your brief: a decision with several open questions behind it, for a CEO or board, gets the deep deck. See [`cobalt-ledger-deep.json`](renderer/examples/cobalt-ledger-deep.json) for a 44-slide example.

**Already have the analysis?** Give it a finished memo or draft deck and ask it to *compile* or *restyle* it into
this format. The analysis stays the source of truth: numbers, rankings and conclusions carry over unchanged, and
anything it cannot trace or that contradicts the source's own arithmetic is flagged for you, not silently fixed.

---

## Gallery

30+ slide types, chosen by what the title says (a ranking, a trend, a bridge, a set of moves, a case, an issue tree,
a map, a cost curve, a marimekko, a bar-table that compares a few items on several measures, a before-and-after
dumbbell, an estimate model, and more). A slide can also pair two exhibits side by side, or point at the part of a
chart its takeaway is about with numbered marks that match the sidebar.

![Six slides from the example deck](docs/readme/gallery.png)

### Seven themes

The layout rules stay the same; only the colors and fonts change. The design is our own: no firm's template, colors or fonts.

![The same slide in seven themes](docs/readme/themes.png)

---

## Checked before you see it

Every deck is a JSON storyline spec that a checker tests before anything is rendered. It fails the deck on things a reviewer would send back:

- a title number that is not on the slide, or a highlight the title does not name
- a sidebar that repeats what the chart already shows
- a calculated number whose formula does not recompute
- an estimate shown without its basis
- a calculation slide that is one step of arithmetic (A ÷ B = C) instead of showing how the number is built
- a title over 25 words, a count word ("four moves") that does not match the slide

This is the checker on the first draft of the example deck, and on the final one:

```text
$ python scripts/check.py cobalt-ledger.json          # first draft
[FAIL] A-03    slide 3    title has 27 words (max 25)
[FAIL] A-03    slide 4    title has 28 words (max 25)
[WARN] D5      slide 2    number '100' in text has no data point; add one (or remove the number)
8 content slides (0 ghost) · 49 data points · 10 sources · 2 fail · 5 warn

$ python scripts/check.py cobalt-ledger.json          # final
[PASS] schema             valid
8 content slides (0 ghost) · 49 data points · 10 sources · 0 fail · 0 warn
```

The renderer then measures every text box with the real fonts and flags anything that would overflow, or that would
only fit by shrinking body text below 12 pt, so nothing spills off the slide and nothing turns too small to read.

---

## Install details

- **Claude Code, inside a session:** `/plugin marketplace add brianlee0113/hire-your-mck`, then `/plugin install hire-your-mck@hire-your-mck`.
- **Other agents** (Cursor, Codex and others that read Agent Skills): `npx skills add brianlee0113/hire-your-mck`. Built and tested on Claude.
- **Claude.ai:** code execution must be on (**Settings → Capabilities**); the skill runs Python to build the files.
- **What happens after the brief:** it asks a few multiple-choice questions, shows you the storyline for approval, then returns `<name>.pptx` and `<name>-sources.xlsx`.
- **Dependencies:** `python-pptx`, `openpyxl`, `jsonschema` and `pillow`, installed on first run if missing.

<details>
<summary>Build from source</summary>

```bash
git clone https://github.com/brianlee0113/hire-your-mck.git
cd hire-your-mck
python tools/build_skill.py          # -> plugin/skills/hire-your-mck/ and dist/hire-your-mck.zip
python tools/build_skill.py --check  # fails if the committed plugin copy is out of date
```

Edit the sources in `skill/`, `renderer/`, `tools/spec/` and `templates/`, never the generated copy in `plugin/`.
</details>

---

## Where the rules come from

- **The original author's rules** from years as a McKinsey consultant (Brian Lee). They win when slide-writing rules conflict.
- **This fork's author's practice** from strategy consulting at Cicero, an MGT Company, and then private equity (Josh Christensen): the issue-first front end and the research loop, the intake and the data-request questionnaire (the way a diligence team asks for a data room), the partner's questions (how is each number produced, which way does cause run, are we comparing on the same yardstick, what would flip the decision), and the financial toolkit (ratios, ROIC, NPV, shareholder value).
- **The method's own sources on iteration:** Conn & McLean's seven steps as a cycle refined round by round, and the partner's problem-solving review; the two-reviewer panel borrows from Andrej Karpathy's LLM Council.
- **Rules measured on 203 publicly available McKinsey decks** (3,257 pages, newer decks weighted more): title length, how often each slide type appears, how slides close, how dense they are. Only public decks were used, such as government meeting packets and conference proceedings. The repository keeps links and abstract rules, never the decks themselves.
- **Widely known consulting practice:** Minto's pyramid, Zelazny's chart choice, MECE, and the standard strategy and finance frameworks.
- **Research on how AI agents search:** Dan Shapiro's [search smuggling](https://www.danshapiro.com/blog/2026/12/search-smuggling/) study, behind the search log and the Q rules.

All of it is in [`skill/references/principles.md`](skill/references/principles.md), with the loop in [`loop.md`](skill/references/loop.md) and the partner in [`partner.md`](skill/references/partner.md).

---

## License

MIT. See [LICENSE](LICENSE).

Map outlines in `renderer/geo/` are built from [Natural Earth](https://www.naturalearthdata.com/) (public domain) by `tools/geo/build_geo.py`; borders follow Natural Earth's de facto boundaries.

*Not affiliated with or endorsed by McKinsey & Company or Cicero, an MGT Company. "McKinsey-style" describes a style of slide writing; the design, themes and code are original. The authors' past employers are named only to describe their experience.*
