# The research loop: gather, test, review, refine

Step 2 of `SKILL.md` and Step 5 of `deep-deck.md`. The hypotheses and the workplan are approved; the storyline is not written yet. The loop tests the hypotheses round after round until the answer stops moving. `check.py` tests the record with LP-01 to LP-04 (`principles.md`, section LP).

## Why a loop

The method has always been a cycle, not a line: a one-day answer first, then refined as the data comes in ("like an accordion", `docs/research/seven-steps.md`), with the team reviewing the answer with its partner between chunks of work. Treating the first answer as final is a named failure. A loop also guards against the opposite failure: searching on and on until something agrees. Each round has a fixed scope, and the loop ends on a rule, not on a feeling.

The pattern is close to Andrej Karpathy's autoresearch loop (fixed scope per round, every round logged, keep what improves, discard what does not), with one difference: a deck has no single score, so progress is judged by convergence and by the partner.

## One round

A round works on **every open hypothesis at once**, not one at a time; subagents can take branches in parallel.

1. **Plan.** List the open hypotheses (no verdict yet, or a verdict the last review sent back). For each, confirm the research frame (`research.frames`: neutral question, population, units, templates, `fixed_at` before its first search). New frames come from the last round's refinements. In round 1, the partner approves the frames before any data is pulled.
2. **Gather.** Run the frames under the data rules of Step 2 of `SKILL.md` and `research-hygiene.md`: the user's data first, the log on, no guessed values or conclusions in a search, every template for every unit, excerpts copied from the page. Give research subagents the frame's question, never the hypothesis or a title.
3. **Test.** For each hypothesis worked on, write its `finding`: `verdict` (`confirmed`, `revised`, `refuted` or `inconclusive`), `confidence` (`high`, `medium`, `low`), a one-line `note` on the evidence, and `would_change` (the evidence that would flip it). Check the evidence against `workplan.kill_if`. A refuted knock-out kills its branch.
4. **Partner review.** Hand the round to the partner (`partner.md`) as a separate agent. It returns must-fix, should-fix and park items and a go or no-go for writing the story.
5. **Refine.** Do the must-fix items or say why not (`status` and `note` on each). Re-cut the tree where a branch died, add the alternatives the partner named, put new questions for the user in `questionnaire`, add frames for the next round. Rewrite the **one-day answer** (situation, complication, resolution) as it stands now.

Record the round in `iterations` (`spec-guide.md`): its number, the hypotheses worked, the searches run, every verdict change with the reason, the partner review, the refinements, and the one-day answer. Then show the user a one-screen summary: what flipped (theirs included), what the partner demanded and what was done, the one-day answer now. Ask: Continue (Recommended) · Redirect · Stop and write the story. Unattended, continue.

## When the loop stops

Stop when one of these holds, and record which in `loop.stop_reason`:

- **converged** (the normal end): every kept hypothesis has a verdict at the confidence the problem needs (`problem.accuracy`, or medium or better), no verdict changed in the last round, and the partner said go with no open must-fix item;
- **budget**: the rounds in `loop.budget` are spent. Ask the user: Run 2 more rounds (Recommended when must-fix items remain) · Stop and report what is open. Unattended, stop. The open items go on the last body slide or in the next steps, plainly: "not yet established";
- **user**: the user chose to stop. Open items are reported the same way.

**Budget:** 3 rounds for up to about 10 open hypotheses, 5 for more or for a deep deck; the user sets it at Checkpoint 2 and can extend it. The budget is a safety net against searching until something agrees, not a target: a question that converges in two rounds stops at two.

A round that changes nothing and finds nothing new is not progress. If two rounds in a row change no verdict while must-fix items stay open, the partner must say what is blocking (missing data, a question only the user can answer) and the loop asks the user rather than searching again.

A round never stops, and a hypothesis is never dropped, because the deck would get long: length follows the analysis (CV rules in `principles.md`).

## After the loop

Only now write the storyline (Step 3 of `SKILL.md`, Step 6 of `deep-deck.md`): the governing thought is the last one-day answer; the titles state the verdicts; nothing refuted survives as a title; inconclusive hypotheses are said to be inconclusive. Then the decision audit (Step 3b) tests the recommendation itself.
