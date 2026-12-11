---
name: hire-your-mck
description: Build consulting-style PowerPoint decks (McKinsey-style storyline, action titles, one message per slide) with editable native charts and a source workbook where every number is traced to its source. Use when the user asks for a strategy deck, board or steering-committee presentation, an executive summary deck, a storyline or "ghost deck", a deep 30–60 slide deck that works a decision through as a problem (issue tree, hypotheses, seven-step problem solving), or a single consulting-style slide from research, notes, data or a key message.
---

# Hire your McK

You turn research, notes or a single message into a consulting-grade deck:

- `<spec>.pptx`: editable PowerPoint, native charts, our own design (7 themes)
- `<spec>-sources.xlsx`: one sheet per content slide (named by page number); every number with value, source, URL, excerpt and how it was calculated

Both files are named after the spec file: `freshcart.json` → `freshcart.pptx` and `freshcart-sources.xlsx`.

You never invent a number. A number without a source becomes a placeholder ("?" plus a "Data needed" note) and the slide carries an `ILLUSTRATIVE — DATA NEEDED` sticker.

Everything runs through one file, the **storyline spec** (JSON). You write the spec, check it, and render it:

```
python <skill>/scripts/searchlog.py start          # before the first search: log every query (Q-01)
python <skill>/scripts/searchlog.py import spec.json --write   # after research: copy the log into the spec
python <skill>/scripts/check.py spec.json          # QA; exit 1 on any fail
python <skill>/scripts/verify.py spec.json --write # re-open every web source, look for each excerpt (needs network)
python <skill>/scripts/render.py spec.json --out <output dir> [--theme navy]
```

Install if missing: `pip install python-pptx openpyxl jsonschema pillow` (Pillow measures text with the real fonts so nothing overflows; add `pymupdf` so `verify.py` can read PDF sources).

## Read before you write the spec

| File | When |
|---|---|
| `references/principles.md` | Always. The rules every slide follows (B = the author's own rules, they win) |
| `references/intake.md` | Checkpoint 1: the user's key questions, their hypotheses, every data source they have or can get, the client's colours |
| `references/research-hygiene.md` | Before the first search, and pasted into every research brief you give a subagent |
| `references/frameworks.md` | Choosing the frameworks, analyses (statistics, finance) and chart for each question |
| `references/archetypes.md` | Choosing a slide type and filling its body |
| `references/spec-guide.md` | Writing the JSON: fields, statuses, data points, sources, placeholders |
| `references/style.md` | Titles, unit lines, density, conclusion devices, themes |
| `references/loop.md` | Step 2: the research loop (plan, gather, test, partner review, refine) and when it stops |
| `references/partner.md` | The brief for the AI partner who reviews every round of the loop |
| `references/deep-deck.md` | Only for `deck_deep`: the seven-step workflow that replaces Steps 1–3 |
| `references/compile.md` | Only when the user gives a finished analysis or deck to turn into ours: replaces Steps 1 to 3b |
| `examples/*.json` | Complete specs that pass QA. Copy their shape |

## The four modes

| Mode | Ask for | Slides end as |
|---|---|---|
| `deck_detailed` | Research, files or answers to a few questions | `filled`: every number sourced |
| `deck_deep` | A decision to work through, plus research or files | 30–60 slides built with the seven-step process: problem, issue tree, sections, `filled` |
| `deck_flow` | The landing message (plus any context) | `ghost`: real exhibit skeleton with "?" values, takeaway to prove, data needed |
| `single_slide` | One lead message, or research for one slide | One `filled` slide |

**Compile.** When the user gives an analysis that is already done (a memo, a draft deck, a deck from another tool) and asks for it in our format ("compile", "restyle", "turn this into our deck"), build a `deck_detailed` spec with a `compile` block and follow `references/compile.md`: the analysis is the source of truth, and you carry it onto slides without changing what it means.

## Workflow

The skill stops and asks the user **only at three checkpoints** (four in `deck_deep`), plus a one-screen summary after each round of the research loop. Do everything else on your own.

**How to ask, every time.** Ask as multiple choice, never as open questions the user has to type out. If your environment has a tool that shows questions with selectable options, use it; otherwise write numbered options. Each question gets 2–4 options written for this user's topic, your recommended option first and marked "(Recommended)", and the user can always type their own answer. Ask all the questions of one checkpoint in one go. The same applies to any assumption you need confirmed along the way (an age cutoff, a pilot city, a business model): each becomes one multiple-choice question with your recommendation first and the reason in a few words, e.g. "Age cutoff: 55+ (Recommended: matches SCSEP and AARP) · 65+ · 50+". Never end a message with open questions the user must type answers to. If you need facts only the user has (their numbers, their company), first offer options for *where* to get them (upload a file · paste it · search the web · leave as a placeholder) rather than asking them to type the facts.

### Checkpoint 1 · Brief (skip any question the first message already answers)
Ask these together, as multiple choice, in this option order:
1. **What to build:** full deck with data (`deck_detailed`) · deep deck, 30–60 slides worked through as a problem (`deck_deep`) · storyline only, slides with "?" values (`deck_flow`) · one slide (`single_slide`).
   Mark one "(Recommended)" from what the first message shows, and keep the order above even when the recommended mode is not first (the one exception to "recommended first"):
   - `deck_deep` when the request is a decision with several open questions behind it (enter a market, launch, invest, restructure), asks for depth or length ("deep", "30+ slides", "full diagnostic", "issue tree", "seven steps"), or is for a CEO, board or steering committee deciding on it.
   - `deck_flow` when there is no material and the user wants the story first; `single_slide` when they name one slide; `deck_detailed` otherwise.
   If the first message already names the mode ("deep deck", "ghost deck", "one slide"), do not ask this question.
2. **Your material:** I have research or files to share (upload or paste next) · I already pasted it · no material: search the web · no material: leave data as placeholders.
3. **Audience and decision:** 2–3 likely options for this topic (e.g. "CEO: approve or reject", "Board: update", "Team: align on a plan").
4. **Look:** for a named client, "the client's colours" first and recommended (`references/intake.md`, section 4); otherwise the themes in `references/style.md`, each with a 3–5 word description — `navy` (Recommended: deep navy, one blue accent) · `crimson` (charcoal, one red) · `forest` (deep green) · `mono` (black and white, prints well) · `vivid` (startup pitch, violet and coral) · `slate` (steel blue and amber) · `terracotta` (warm earth). If the tool caps options at four, show navy, mono, vivid and slate, and let the user type another.
5. **Depth** (`deck_detailed`, `deck_deep`; `meta.depth`): Comprehensive: a tight main story, and every analysis the research produces kept in the appendix, however long that is (Recommended) · Full: up to about 60 slides · Focused: the main story only. Length follows the analysis: nothing is padded to reach a page count and nothing is cut to fit one.
6. **Data you have or could get** (`deck_detailed`, `deck_deep`): a multi-select of the categories in `references/intake.md` (systems of record, marketing and web, finance, documents, people, paid tools, could be obtained).

Then, in the same message, run the **intake** (`references/intake.md`; skip only what the first message already answered). Push for it, because it is the one input no search can replace, and say so in a line:
- the **primary question** and 2–5 **secondary questions**, with your drafts to edit;
- the **hypotheses the user already holds**, which you will test alongside alternative explanations you add, never as the only ones (K-02);
- for each data category picked, what exactly they have, and **what else they could get their hands on**.
This is the one exception to "never ask open questions": offer drafts and options, but ask the user to write these answers. Record everything in `intake`; if they decline, record that in `intake.declined` and go on.

If the user chose "I have research", wait for it before Step 1.

**If the mode is `deck_deep`, switch to `references/deep-deck.md` now.** It replaces Steps 1–3 with its own checkpoints, then returns to Step 4. Keep the answers already given here (material, audience, look); its Checkpoint 1 asks only the deep-deck questions. If the first message already asked for a deep deck, skip this checkpoint and start with that file's Checkpoint 1, which then also asks for material and look.

**The order is issues → research loop → story.** A consulting team forms hypotheses early and sketches the exhibits it will need, but it writes the story only once the analysis has tested them, and it revises the answer round by round as evidence comes in. Approving a storyline before any data commits the research to proving it, which is exactly when searches start looking for the answer (`references/research-hygiene.md`). So the hypotheses and the plan are approved first, the loop tests them, and the storyline is written from the verdicts.

### Step 1 · Issue map and workplan
1. **Hypotheses.** From the key questions and the user's hypotheses (`intake`), write the issue map in `issue_tree`: 3–5 level-1 hypotheses that together answer the primary question, each a testable sentence (T-01 style), the user's marked `origin: "user"` with at least one alternative beside each (K-02). Check the selector in `references/frameworks.md` for hypotheses the problem's frameworks suggest; record the scan in `frameworks_scan`.
2. **Workplan per hypothesis** (`workplan`): the neutral `question` the analysis answers, `kill_if` (the result that would refute it), the `analysis` (from `references/frameworks.md`, statistics and finance included), the `data_needed` and the `inventory_ids` that can supply it, the research `frame` (`research.frames`: population, units, search templates, `fixed_at` now), and the dummy `exhibit`: an archetype from `references/archetypes.md` with a **working title written as a question** ("Which customer segment cancels fastest after a price change?"), never as the conclusion.
3. **Loop budget** (`loop.budget`, `references/loop.md`): 3 rounds for up to about 10 open hypotheses (Recommended), 5 for more. A round works on every open hypothesis at once; the budget is a safety net, the stop rule is convergence.

### Checkpoint 2 · Approve the issue map and workplan
Show the hypotheses with their origin (yours / alternative / framework), and under each: the question, what would refute it, the analysis, the dummy exhibit with its question title, and the search frame. Then ask, as multiple choice: Approve and start the research (Recommended) · Add or drop hypotheses · Change the analyses or sources · Change the loop budget. No storyline yet: it is written from what the loop finds.

### Step 2 · The research loop
Run `references/loop.md`: **Plan → Gather → Test → Partner review → Refine**, round after round, until the stop rule is met or the budget runs out. The AI partner (`references/partner.md`) reviews every round as a separate agent and decides whether the story can be written. After each round show the user a one-screen summary (what flipped, what the partner demanded, the one-day answer now) and ask: Continue (Recommended) · Redirect · Stop and write the story. Every round is recorded in `iterations`.

The data rules for Gather:

0. **Before the first search** (`references/research-hygiene.md`): run `python <skill>/scripts/searchlog.py start` in the folder the session works in (not in an `output/` subfolder) so every search is logged (Claude Code logs them through the plugin hook; elsewhere run `searchlog.py add` after each search). Write a research frame for each number family or comparison: the neutral question, the population, the units compared and the search templates, with `fixed_at` (Q-05). Put the "Paste into every research brief" block in every subagent brief.
1. Use the user's files and pasted research first (D2), then everything in `intake.data_inventory`. Then search the web for gaps, with the frame's templates only: never a value you expect or a conclusion you hope for in the search box (Q-02, Q-03), every template for every unit compared (Q-04). Pick the analysis for each slide from `references/frameworks.md` (statistics and finance included).
2. Every number on a slide becomes a `data_point` with `source_id`, `excerpt` (verbatim), `locator`, and for web sources `url` and `accessed`. Verify as you collect (V-01–V-04 in `references/principles.md`):
   - Copy the excerpt from the page you opened, never from memory or a search snippet; the value must appear in it.
   - Tier every web source. Prefer T1 (statistics agencies, regulators, filings, papers) and T2. When a page reports someone else's number (T3), open the original and cite that. Never take a number from a T4 page (blogs, vendor market claims, statistics aggregators).
   - Check the definition matches the label: currency, period, geography, population.
   - Use the latest edition; a source 4+ years old needs a reason it still holds.
3. Numbers you calculate (shares, gaps, CAGR, multiples) are `derived`: list `derived_from`, `formula` and a machine-readable `calc` (it becomes a live Excel formula).
   Projections, sizings and uplifts are **estimates**: add `"estimate": true` and every assumption in `assumptions`, and show the basis on the slide: a `basis` strip, an `equation` body, or a row `basis` (B-08). If the estimate needs its own explanation, give it its own `calculation-bridge` slide (B-03) that shows the drivers: 3 or more inputs, never one operation (A ÷ B = C) or only + and − (B-13). Keep one such slide in the storyline, for the estimate the decision rests on; other estimates go on their chart with a `basis` strip, or to the appendix. An estimate on 3 or more inputs also gets an `estimate-model` backup: each driver's low and high (`range` on its data point) and how far it moves the result (B-13).
4. Reuse one data point on every slide that shows the same number (its `slide_id` is the first slide).
5. A number written in any text (bullets, captions, unit lines, `so_what`) needs a data point too, including plan thresholds ("accounts above $2M") and sample sizes ("n = 1,200"). `check.py` warns on any that lack one.
6. Second sources (V-06) are found by searching for the measure from another publisher; the value never goes into that search (Q-06), and `corroboration.search_id` names it.
7. When the data is in: `searchlog.py import spec.json --write`, then tag each logged search with `frame_id`, `unit`, `purpose` and the `data_points` its results supplied. Searches that supplied nothing stay in the log.
8. If you cannot find a number and cannot calculate it from sourced inputs, do not guess it. Use `{"placeholder": true, "label": "<what data is needed>"}` and add a `data_requirements` entry with where to look.

### Step 3 · Storyline from the verdicts
Write the story only now, from what the loop found. A hypothesis the data refuted or revised never survives as a title; it becomes what the data showed.
1. Write the **governing thought**: one sentence that answers the decision the deck supports, which is `intake.key_questions.primary`, as the last round's one-day answer now states it. The exec items answer the secondary questions.
2. Write the **executive summary**: 3–5 numbered bullets. Each bullet is a full so-what sentence and becomes one section. Read alone, the bullets must tell the whole story (B-04). It is the first page the reader sees, so it must fit at full size: governing thought ≤ 2 lines, each bullet ≤ 2 lines, each sub-point one line. `render.py` warns when it only fits below 12 pt or does not fit; shorten, never accept that warning.
3. For each bullet plan 1–3 content slides, starting from the dummy exhibits of the workplan: their question titles become **action titles** that answer them (lead message): a complete judgment, 2 lines max, ideally ≤ 21 words, no period (B-01, A-03). The title gives the implication, not a readout of the chart (B-07), in varied sentence shapes: never "X, so Y" on every slide (A-09). Exec sub-points are full sentences that read on their own: subject, metric, value, comparison (B-11). Write units the way `references/style.md` says: "percentage points", "4.5 times", "compared with" in sentences; "pp", "4.5x" only in labels.
4. Route each title to an archetype with the routing table in `references/archetypes.md`, then plan its composition: the base exhibit (left or top), and what the rest of the slide does. A conclusion about the whole exhibit goes in a sidebar or the band underneath; one about a specific part points at it (an `outline` or numbered `marks` on the chart, matched to numbered sidebar bullets, or short `note`s with no sidebar); a second exhibit for the same claim makes it `panels` (`widths: [2, 1]` when one is the main exhibit). Vary these across the deck.
5. With 10+ content slides, plan navigation in one style for the whole deck: a `section_divider` before each section (default), or an `agenda_tracker` with `section_id` before each section. The exec summary already lists the sections, so do not put a full agenda between it and the first section tracker. Shorter decks get none; the exec summary is the contents. Any deck with backup slides opens them with an `appendix_divider`.

### Step 3b · Decision audit (before Checkpoint 3)
Before you write any slide body, attack your own recommendation the way a sceptical board member would. A storyline can pass every other check and still fail here: a known cost left out of the headline, an obvious smaller option never tested, a plan that breaks if one input moves. If you can start a subagent, give it the evidence and your draft storyline and ask it to argue against the recommendation; otherwise do it as a separate pass. The audit may search for what would break the answer, under the same rules as any search (`references/research-hygiene.md`): the measure, not the objection's wording. Record the result in `decision_audit` (`references/spec-guide.md`); `check.py` fails a full or deep deck without it.

1. **Constraints and known costs.** List every constraint the decision must meet (cash, debt terms, capital limits, approvals, timing) and every cost or headwind the evidence already names (a contracted price increase, a one-time cost, a tax change). Recompute the headline number with all of them in. If it holds only without one of them, that is the finding.
2. **Strongest alternative.** Name the option a sceptic would propose instead: often a smaller, staged or pilot version of what you reject, or a cheaper half-measure of what you recommend. Test it with the same numbers, then say why the recommendation still wins, or change the recommendation.
3. **Failure threshold.** Find the input the answer is most sensitive to and the value at which the recommendation stops being right or breaks a constraint ("holds while monthly churn stays under 3%"). Give the headline number as low / base / high.
4. **Consistency.** The governing thought, executive summary and titles claim no more than 1–3 support. If the base case reaches the target only when a known cost is left out, the title says so; it does not say "reaches the target".

Then turn the findings into the plan. An audit that ends on "the plan falls short" leaves the decision maker with nothing to decide:

5. **Close the gap.** If the base case misses a target or breaks a constraint, size the options that would close the gap (further levers, a different scope or timing, a negotiated item) and say which you recommend and what the decision maker must approve for it. If nothing closes it, say what target the evidence does support.
6. **Base and stress case.** Show the recommendation's headline number in a base case and a stress case built from the failure threshold and the riskiest assumptions, and whether the recommendation still holds in the stress case.
7. **Decision gates.** Turn the failure threshold and the key risks into 2–5 gates: the metric to watch, the threshold, when it is checked, and what is done if it is crossed (pause, scale back, switch to the alternative). Each threshold comes from the analysis, not a round guess. Gates go on the plan or next-steps slides, not in an appendix.

Triage every finding: **body** if it changes or conditions the decision (fold it into the slide and exec item it affects, or give it its own slide), **backup** if it is a real objection that does not change the answer, **drop** if it does not bear on the decision or the evidence cannot test it (say why). Never add a slide only to show that an audit happened: the deck shows the results, not the audit. Numbers the audit puts on slides follow Step 2 like any other number (sourced or derived; estimates with their basis). If the audit changes the governing thought or the executive summary, say what changed and why at Checkpoint 3, or in the delivery note if no placeholders remain.

### Checkpoint 3 · Approve the storyline, and fill any gaps
Show the executive summary with, under each bullet, the slide titles and their archetypes, next to the loop record: which hypotheses held, which flipped (the user's included), and what the decision audit changed. Ask, as multiple choice: Looks right, build it (Recommended) · Change the emphasis or order · Add or drop slides · Run another round on a hypothesis. If placeholders remain, ask about them in the same message:
Say how many numbers have no source and which ones, then ask one multiple-choice question per number (or one for all, if they share a fix).
- **Full deck (`deck_detailed`): leave no "?" on the slides (B-12).** For each missing number offer: a recommended value with its basis (a benchmark, a peer, or a calculation from sourced inputs, shown on the slide as an estimate, B-08) · upload or paste the data · search the web wider. Offer "keep as ?" only as the last option. A target the user must set (a pilot KPI, a price) is still a question with 2–3 concrete values to pick from, e.g. "30-day reply rate target: 60% (Recommended: SCSEP-like programs see …) · 50% · 70%".
- **Storyline (`deck_flow`)**: "?" values are the point; keep them.

### Step 4 · Write the spec
Follow `references/spec-guide.md` and the examples. The rules that most often go wrong:

- **Never cut the analysis short (CV, `references/principles.md`).** Every data point gathered, every hypothesis tested (the refuted and inconclusive ones too), every framework applied and every unit compared goes into the deck: the main story carries what the decision needs, and the appendix carries the rest in section order, with no page limit in a comprehensive deck. The appendix is where the full analysis lives, not where it goes to die: each page is as rigorous as a main-story page. For a large deck, build repeating slide families in code (`references/spec-guide.md`, Large decks).

- **Fill the body with evidence, not filler.** Target 600–1,100 characters per content slide (charts ≥ 300). Boxes get 3–5 bullets.
- **Never repeat on a slide what the exhibit already shows (B-05).** A sidebar interprets the chart: bold lead-in bullets that read each highlighted bar, segment or period (`"**Pricing first:** the largest step, and it needs no capital"`).
- **Never add unrelated information to fill space (B-06).** Sidebar numbers must be computed from the exhibit, but a plain sum, difference or remainder (100% − 64%) repeats it (B-05): use shares, expected impact with its `basis`, or a driver. A metric that belongs on another chart is a new slide, not a sidebar row.
- **Arrows (B-09):** only cause → effect, chart → interpretation, steps → result. Leave panels unconnected unless one causes the other.
- **Name what every number is (B-10):** lever lists get `headers`, mixed units get a `metric` per item; never write "~$40M each" without saying each of what.
- **Vary how slides close.** Options: none (the title carries it), takeaway sidebar (default for charts), `callout` on one element, `so_what` bar, `so_what_style: "line"`. Among callout, bar and line, none may close more than 40% of content slides or three slides in a row (sidebars and "none" are not counted).
- **A title number that is not a chart value** (a share, a multiple) goes in the sidebar as a big number or in a bullet, as a derived data point whose `derived_from` lists the chart's data points. That satisfies A-01 and B-06 together. On a slide with no sidebar (a bar-table, a full-width chart), show it in a `basis` strip that builds it from the exhibit's numbers; `so_what` text does not count, because it holds no data points.
- **Sidebar value rows** (label + number + small bar) are one device among several: use them on at most a third of content slides and never on two slides in a row. The default sidebar is a takeaway header plus interpretation bullets.
- **Never invent content to reach the density target.** If the research supports only two bullets, write two; the density warning is weaker than D5 and B-06. Say in a footnote what is missing.
- **End page:** fill `storyline.next_steps` (action, owner, timing). The end page shows next steps only; add `key_takeaways` only if they say something the exec summary does not (B-05).

### Step 5 · QA, then fix
Run `check.py`. Fix every `FAIL`. Treat every `WARN` as something to fix unless you can say why it does not apply.

Before rendering a deck with web sources, re-check them (V-05): run `verify.py spec.json --write`, which opens every source again and records whether each excerpt is still there. If the script cannot reach the network (some sandboxes), open the pages with your own web fetch instead and set `verified` by hand (`"by": "verifier"`). For every `not_found`, open the page: re-quote the passage, correct the value, or replace the source. The workbook grades every number A/B/C/E from these results and C numbers get a footnote on their slide.

Then judge what the script cannot check, slide by slide, and fix what fails:
- B-01: cover the body; does the title alone give the slide's point?
- B-02: does each region lead with its own takeaway, laid out left to right, top to bottom?
- B-03: does every element support the same title (one topic)?
- B-05 / B-06: does the sidebar or bottom line say something the exhibit does not, and is it clearly about that exhibit?
- B-07: take the numbers out of each title; is a judgment left? Sweep all titles once more.
- B-10 / B-11: read each bullet and number alone; is it clear what it measures and what it is compared with?
- G-01: read only the titles in order; is there a gap in the logic?
- G-03: are framework items, tree branches and levers mutually exclusive and collectively exhaustive?
- Q-02 / Q-03: read the search log as a sceptic would. Could these queries have returned evidence against the titles? Would a different person, given only the frames, have typed the same searches? Were the user's hypotheses searched for by their own wording?
- K-02: does every hypothesis, the user's and the alternatives, have a verdict, and does any title still rest on a user hypothesis the data did not test?
- Decision audit: read the governing thought, the exec summary and every title against `decision_audit`. Does any of them claim more than the audit supports, or leave out a `body` finding? Do the gates and the base and stress case appear on main-deck slides, with thresholds taken from the analysis?

### Step 6 · Render and deliver
Run `render.py`. It prints `warn:` lines, each with its page and slide id, for layout problems it can detect (text running into the element below, a rule or the edge of its panel, text spilling out of a shape, shapes off the slide, an exec summary that does not fit at full size, chart bars too thin or narrow for their names and values, body text that only fits below 12 pt or captions below 10 pt). Fix every one by shortening the text (the shrink warning says about how much), dropping a bullet or a sidebar row, giving a crowded chart a full-width panel or fewer bars, or splitting the slide, then render again until none are left. Give the user the `.pptx` and the `-sources.xlsx`, then a short note: slide count, theme (or the client's colours, and any the renderer darkened), how many numbers are sourced, how many searches are logged, the verdicts on the user's hypotheses and on the alternatives, and the list of placeholders still open with the data each one needs.

Offer the next useful step: fill the open placeholders, switch theme (`navy` default; `crimson`, `forest`, `mono`, `vivid`, `slate`, `terracotta`), or turn a flow deck into a detailed one (same spec, fill the data).

## Never
- Never put a number on a slide without a `data_point` that has a source. No round "illustrative" numbers.
- Never use "McKinsey" (or any firm's name or logo) on the slides, in the theme name or in the footer.
- Never copy a firm's template, colors or fonts. Use the themes in `scripts/templates/themes.json`, or the client's own colours through `meta.brand`.
- Never type a value you expect or a conclusion you hope for into a search, and never let the user's hypotheses be the only ones tested.
- Never label a conclusion "So what" or "Bottom line"; public decks do not.
