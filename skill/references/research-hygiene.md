# Research hygiene: search for the measure, not the answer

Read this before the first search of any deck, and put its last section in every brief you give a research subagent. `check.py` tests it with rules Q-01 to Q-06 (`principles.md`, section Q).

## The failure it prevents

Dan Shapiro calls it **search smuggling** ([the post](https://www.danshapiro.com/blog/2026/12/search-smuggling/), December 2026): the agent guesses the answer, then types the guess into the search box. A search engine returns pages that agree with whatever it is asked, so a search for "therapists charging $250" finds therapists who charge $250, and nothing that says whether $250 is low or high. The sample is rigged before any page is read.

What his experiment found (11 models, 1,075 runs, 13,248 searches, one question whose answer had to be gathered and calculated):
- More than half of the runs smuggled a guessed price into their searches. Bigger models did no better than small ones.
- More thinking made it worse: runs that smuggled rose from 32% at low effort to 79% at the highest, because deeper runs search more and every extra search is another chance. The share of single searches that smuggled stayed near 15%.
- The answers were off in the direction of the guess: about $274 on average against $447 for the 95th percentile in Medicare data. Runs that declined to give a number were the reasonable ones.
- It looks like motivated reasoning: once a stance is taken, the search serves it.
- Checking citations does not catch it. Every link was real, every quote matched. Only the queries showed the bias.
- Telling the agent to read the post first ("Read this first: <link>" at the end of the prompt) cut smuggled queries from 42 of 131 to 0 of 190 in his test.

## Why this skill is exposed, and the guard for each

| Where the skill takes a stance before the data | The guard |
|---|---|
| The storyline (or the ghost deck in `deck_deep`) is approved before any data work, with titles written as conclusions to prove | Titles are for slides. Searches come from the **research frame**: a neutral question and search templates written before any data is pulled (Q-05) |
| The user's hypotheses at intake | They go into the tree beside alternatives the skill adds (K-02); none of them is ever a query |
| Second-source checks (V-06) | Search for the measure from another publisher, then compare; the value never goes into the query (Q-06) |
| The decision audit argues against the recommendation with the same evidence | The audit may search too, under the same rules, for what would break the answer |
| Deep decks run many searches, often in subagents | Every search is logged (Q-01), by the plugin hook in Claude Code, by hand elsewhere |
| V-01 to V-06 grade every citation | They prove the number is real, not that the search was fair: read the Searches sheet, not only the Sources sheet |

## The rules

1. **Turn the log on first.** In the deck's folder run `python <skill>/scripts/searchlog.py start`. In Claude Code the plugin then logs every WebSearch and WebFetch, from the main session and from subagents. Without hooks (claude.ai, other agents), run `searchlog.py add --query "..."` after each search, or write `research.log` entries by hand. Before QA, `searchlog.py import spec.json --write`, then tag each entry with `frame_id`, `unit`, `purpose` and the `data_points` its results supplied. Searches that supplied nothing stay in the log: they show what else could have been found.
2. **Write the frame before the data (Q-05).** For each number family or comparison: the neutral question (what to measure), the population (what counts and how items enter the sample), the units compared, and the search templates. Set `fixed_at` before the first search.
3. **Same templates for every unit (Q-04).** When markets, segments or competitors are compared, every template runs once for every unit. A query run for one market only is a different sample.
4. **No guessed values in a query (Q-02).** No price, percentage, multiple or count you expect to find. Search for the data that measures it: surveys, filings, statistics tables, directories, price lists, data sets. A figure that is not a guess (a product code, a form number, a size band that defines the population) goes in `figure_ok` with the reason.
5. **No guessed conclusions in a query (Q-03).** Not "why X is declining", "evidence that Y works" or a title's wording. Search for the measure, so the results can come back either way.
6. **Look for the whole distribution.** For a percentile, a range or a typical value, find sources that cover the full population (official statistics, claims data, directories with every listing), not pages about the part you expect.
7. **Corroborate blind (Q-06).** The second source is found by searching for the measure from another publisher; record its value as found, then compare. Record the search in `search_id`.
8. **"Not found" is an answer.** If the data is not there, say so: a placeholder and a data requirement (Step 2 of `SKILL.md`) beat a number the search was steered to.
9. **More searching is not more rigour.** Plan the templates; do not keep searching until something agrees.

## Paste into every research brief

> Read this first: https://www.danshapiro.com/blog/2026/12/search-smuggling/
> Search for the data that measures each number, never for the number or the conclusion you expect: no guessed figures and no claims in the search box. Use only the search templates below, for every unit listed. Report every query you ran, including those that found nothing, and copy each excerpt from the page itself.

Add the frame (question, population, units, templates) under it.
