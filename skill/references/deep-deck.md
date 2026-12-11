# Deep decks (`deck_deep`): the seven-step workflow

Use this file instead of Steps 1–3 of `SKILL.md` when the user picks a deep deck (30–60 slides). Steps 4–6 of `SKILL.md` (write the spec, QA, render) still apply. The process follows Conn & McLean, *Bulletproof Problem Solving* (define · disaggregate · prioritize · workplan · analyze · synthesize · communicate), and the layout follows long public decks (rules P, T and L in `principles.md`, section D).

A deep deck stops at **four checkpoints**, one more than the other modes, plus a one-screen summary after each round of the research loop: a wrong problem or tree costs 50 slides, so both are confirmed before any data work, and the story is approved only after the loop (Checkpoint 4). Ask every checkpoint as multiple choice, recommendation first (see "How to ask" in `SKILL.md`). Before them comes the **intake** (`intake.md`): the user's key questions, the hypotheses they already hold, every data source they have or could get, and the client's colours. Push for it; it is the input no search replaces.

The front end runs in the order a consulting team uses: issue identification → issue analysis → problem definition worksheet → issue tree → issue analysis worksheet → issue analysis workplan → project questionnaire (Steps 0 to 4b below). The issue tree is one tool in that sequence, not the starting point: frameworks (`frameworks.md`) and the user's own questions feed it.

`examples/cobalt-ledger-deep.json` is a complete deep deck (44 slides, 165 sourced numbers) built this way: copy its shape for `problem`, `issue_tree`, `sections` and the appendix.

Everything you decide goes into the spec as you go: `intake`, `issues`, `frameworks_scan`, `problem`, `issue_tree`, `research.frames`, `questionnaire`, `sections`, then slides. Write and check one section at a time; a 50-slide spec written in one pass is hard to fix.

## Step 0 · Identify and analyse the issues

**Issue identification** (`issues`, K-05). List every issue on the table before deciding what the problem is: the user's primary and secondary questions, the hypotheses they gave, what their material shows, and what a **framework scan** turns up. For the scan, check the problem against the selector in `frameworks.md` and record every framework you considered in `frameworks_scan`, applied or not, with the reason (K-04: at least three). Each applied framework adds its issues and candidate hypotheses.

**Issue analysis.** Sort the list: mark each issue a `symptom`, `cause`, `question`, `constraint` or `opportunity`; rate its `importance`; merge duplicates; put what the decision maker does not own `out_of_scope` with a `reason`. Symptoms are not causes: "sales fell" is a symptom; the tree tests what could cause it. The kept issues are the raw material of the problem statement and the tree.

## Step 1 · Define the problem → Checkpoint 1

Draft the problem definition worksheet from the kept issues, the key questions and the user's material (`problem` in the spec):
- **statement**: one question, outcome-focused, measurable, time-bound, at the highest level the decision maker owns. "Should we launch a mid-market AP product by Q3 2027, and at what price?", not "Mid-market AP market".
- **decision_maker**, **success_criteria** (how they judge the answer), **deadline**, **accuracy** needed, **out_of_scope**.

Checkpoint 1 asks, in one go (skip what the first message or the brief in `SKILL.md` already answered):
1. **Problem statement:** 2–3 drafts that differ in scope or level, the recommended one first.
2. **Out of scope:** the boundaries you assumed, to confirm or change.
3. **Deck type** (`meta.deck_type`): client diagnostic (Recommended for a company decision: summary, sizing, ends on how to make it happen) · policy analysis (methodology and sensitivities, large appendix) · research report (key questions as the agenda, ends on takeaways).
4. **Depth** (`meta.depth`): Comprehensive: a main story of 30–60 slides, and an appendix that holds every analysis the research produces, however long that is (Recommended) · Full: 40–60 slides · Focused: 30–40 slides. Length follows the analysis: never padded, never cut to fit.
5. **Material, audience and look:** as in Checkpoint 1 of `SKILL.md`, only if that checkpoint was skipped because the first message already asked for a deep deck. Never ask them twice.
6. **The issues:** the kept issues in one list, symptoms apart from causes, with what you put out of scope; the frameworks you will apply.

## Step 2 · Disaggregate

Build the issue tree (`issue_tree`) from the kept issues and the hypotheses. Draft 2–3 trees that cut the problem differently (by customer and product, by value driver, by the decision's conditions, by a framework such as a value-driver tree or the five forces) and recommend one.
- **The user's hypotheses go in, with alternatives beside them** (K-02). Mark each node's `origin`: `user`, `skill` or `framework`. For every user hypothesis, the tree also holds at least one competing explanation; a tree that only arranges the user's views is a checklist, not an investigation.
- Level 1: 3–5 branches, mutually exclusive and collectively exhaustive. Each becomes one section.
- Every node is a testable **hypothesis sentence**, never a label: "Mid-market firms will pay for AP automation within two years", not "Demand".
- Leaves are specific enough that one analysis can confirm or kill them.

## Step 3 · Prioritize → Checkpoint 2

Score every leaf on **importance** (how much the answer depends on it) and **influence** (can the decision maker move it): high · medium · low. Cut big branches nobody can move, and small ones, with a `cut_reason`; they go to the appendix slide "What we did not pursue". Give every kept node a code: "2" for a branch, "2a" for its leaf.

Checkpoint 2 shows the recommended tree as an indented list (code, hypothesis, scores, kept or cut with the reason) and the alternative cuts in one line each. Ask: build on this tree (Recommended) · use alternative cut B · change branches · keep a cut branch. The approved level-1 branches are the sections.

## Step 4 · Workplan and ghost deck → Checkpoint 3

For each kept leaf write the **issue analysis worksheet** and the **workplan** in its `workplan`:
- **Worksheet:** the neutral `question` the analysis answers (what to measure, never the hypothesis reworded), the `analysis` that would prove or kill the hypothesis (pick it from `frameworks.md`, statistics and finance included), the `data_needed`, and the `inventory_ids` that can supply it from `intake.data_inventory`.
- **Research frame** (`research.frames`, `workplan.frame`; Q-04, Q-05, `research-hygiene.md`): for every leaf that needs outside data, the population, the units compared and the search templates, with `fixed_at` set now, before any data is pulled. The ghost titles below are conclusions to prove on slides; they never become searches.
- **Workplan:** the dummied exhibit (archetype and axes), candidate sources, `owner`, `timing`, and `knock_out: true` for analyses that could end a branch on their own. Run those first.

## Step 4b · Project questionnaire

Turn every gap the worksheet found into a question the user can send (`questionnaire`, K-06, `intake.md`): data still `can_get` or `unknown` in the inventory, how each key number is produced in the client's systems, which way cause runs for each driver the tree relies on, and the interviews to hold. Group by recipient; show it at Checkpoint 3 ready to send.

Write the **one-day answer** in three parts (`problem.one_day_answer`): situation, complication, resolution. It is version 1 of the answer the research loop will revise round by round (`iterations`), not a storyline to prove.

Then lay out the ghost deck with the long-deck grammar (all slides `ghost`):
- **Front matter, 3–4 slides:** cover, "Key questions" (`{"id": "q", "role": "problem_statement", "status": "filled"}`: the problem statement and one numbered question per section, from `sections[].question`; it needs no exec item), exec summary. No separate full agenda: the exec summary lists the sections, and the tracker before section 1 is the first contents page.
- **Per section:** the agenda again with the section highlighted (`agenda_tracker` with `section_id`), then a **lead slide** that states the section's answer and indexes its leaves (`numbered-levers` with headers such as ["Finding", "Evidence"], `framework-pillars` or `comparison-table`, codes "2a", "2b"), then 1–3 evidence slides per leaf (up to 7 for the one that matters most). Evidence slides set `tree_node`; the renderer puts the code ("2a:") before the title. Methodology a section needs gets one short slide there; full detail goes in the appendix.
- **Storyline order:** context and baseline → size of the prize → deep dives by branch → implications → how to make it happen (last, `deck_type` client diagnostic).
- **Sections over ~20 slides** split into sub-sections (`parent_id`), each with its own tracker and lead slide.
- **Appendix** (15–30% of a focused or full deck; in a comprehensive deck, everything the main story does not carry, however long) opens with an `appendix_divider` (it lists the backup pages; the agenda gains an Appendix row), then follows the order of the main sections: what we did not pursue, methodology, assumptions, extra cases, "(1/2)" continuations of long tables.
- Ghost titles are **working titles written as the questions the slide will answer** ("How fast are invoice volumes growing against finance headcount?"), not the hypotheses stated as conclusions. They become action titles only in Step 6, from the verdicts (A-09 shapes then). A conclusion written before the data is the commitment that steers searches toward it (`research-hygiene.md`).
- **Pick slide types from the whole catalog (A-13).** Before defaulting to a bar chart or a table, check each leaf against the routing rows for `scatter-bubble` (two measures move together), `heatmap` (many items × several measures), `framework-pillars` and `text-columns`. Leave out `statement` pages (keynote style). Appendix pages carry the same density as body pages: a list of prices or definitions gets the columns that make it useful (what is included, a note per row), never a bare two-column list. A 40-slide deck that uses none of them is a warning sign. Put "what it means for us" in the sidebar `implication`, not in a bullet.

Set the loop budget (`loop.budget`, `loop.md`): 5 rounds for a deep deck (Recommended), more for a very large tree; a round works on every open leaf at once.

Run `check.py`. Checkpoint 3 shows the ghost deck as a list per section (code, title, archetype) with the slide count and the appendix share, and the project questionnaire. Ask: build it (Recommended) · change the order or emphasis · add or drop slides · and whether the questionnaire goes out now.

## Step 5 · Analyze: the research loop

Run the loop in `loop.md`: **Plan → Gather → Test → Partner review → Refine**, round after round, until it converges or the budget is spent. In a deep deck the partner is a **panel** of two independent reviewers, an evidence partner and a decision partner (`partner.md`). Record every round in `iterations`; after each round show the user the one-screen summary and ask: Continue (Recommended) · Redirect · Stop and synthesize.

Within each round's Gather: turn the search log on first (`searchlog.py start`, `research-hygiene.md`). When you hand research to subagents, give them the leaf's research frame and the "Paste into every research brief" block from `research-hygiene.md`, and tell them to copy each excerpt from the page text itself, not from a reader's markdown table or a shortened quote, and to give the population, period and base of every survey number; the independent verifier will check exactly that. Never give a research subagent the ghost title or the hypothesis as its task: give it the frame's question. Collect data leaf by leaf as in Step 2 of `SKILL.md` (sources first from the user, then the web; V-01–V-04). Order of work: knock-out analyses first, then by importance. Do an order-of-magnitude pass (a quick min / likely / max) before any detailed model.

After each leaf, record the `finding`: **confirmed**, **revised** (true with a different size, segment or timing), **refuted** or **inconclusive**, with its `confidence`, a one-line `note` and `would_change`. A refuted knock-out kills its branch: go back to Step 2 for that branch (re-cut or prune) instead of filling slides that no longer hold.

## Step 6 · Synthesize → Checkpoint 4

Only when the loop has stopped (`loop.stop_reason`). Redraw the tree with the verdicts. A tree where every hypothesis came back confirmed deserves a second look: re-read the search log for steered searches before accepting it. Rewrite every refuted or revised title to what the data shows (T-04 fails if a title still states a refuted hypothesis). Then rewrite the governing thought and the exec summary from the verdicts: one bold bullet per section, 2–3 sub-points per bullet.

Then run the decision audit (Step 3b of `SKILL.md`) on the new answer. The tree tests your hypotheses; the audit tests the recommendation against the constraints, the strongest alternative (including one the tree never held) and its failure threshold.

Checkpoint 4 shows which hypotheses flipped and the new governing thought, together with the open placeholders (Checkpoint 3 of `SKILL.md`). Ask: accept the new answer (Recommended) · change the emphasis · and, per open number, the usual choices.

## Step 7 · Communicate

Continue with Steps 4–6 of `SKILL.md`: write the bodies, run `check.py` until every fail is fixed, judge the LLM checks, render. Before rendering, close the loop against the worksheet: does the answer meet the success criteria, respect the out-of-scope list and the accuracy agreed? Say so on the last body slide or in the next steps.

### Source check, second pass (before rendering)

1. **Corroborate the key numbers (V-06, Q-06).** For every number in a title or the exec summary, search for a second, independent source (another publisher that does not cite the first) by searching for the measure, never the value, and add it to `corroboration` with its own excerpt and the `search_id` of the search that found it. If the values differ by more than 2%, keep the better source and say why in `note`. Where no second source exists, leave it: the number stays grade B and `check.py` lists it.
2. **Re-check the pages (V-05).** Run `verify.py spec.json --write`. Without network access, open each source with your own web fetch and record `verified` by hand. Resolve every `not_found`.
3. **Independent verifier.** Someone who did not write the deck re-traces the numbers. In Claude Code, start a subagent with only the spec path and this brief: "For every title and exec summary number, and 10 other numbers picked at random, open the source URL, find the value, and report: id, value found, match or not, and what differs. Read the slide's footnotes first: a newer value left out on purpose, with the reason footnoted, is not stale. Do not edit the spec." In claude.ai (no subagents), do it as a separate pass: put the deck aside, then go through the same list source by source. Judge each finding before applying it (the verifier sees less context than you), fix what holds, and set `verified.by` to `"verifier"` for the numbers it confirmed.
4. **Search audit (Q-01–Q-06).** `searchlog.py import spec.json --write`, tag the entries, then read the log the way the verifier reads sources: would these searches have found evidence against the titles? Were any of the user's hypotheses searched for by their own wording? Re-run any frame that was searched unevenly.
5. Run `check.py` again, then render. The workbook shows every number's grade; grade C numbers get a footnote on their slide. The Intake sheet lists the questions, hypotheses and data; the Searches sheet lists every query.

In the delivery note, add the tree verdicts (how many leaves confirmed, revised, refuted, and how the user's own hypotheses fared against the alternatives), the grade count (A/B/C/E) and the number of logged searches next to the sourced-number count.
