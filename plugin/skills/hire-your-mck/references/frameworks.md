# Frameworks and analysis tools

Use this file twice.

1. **Framework scan (issue identification).** Before you draft the issue tree (Step 2 of `deep-deck.md`) or the issue map (Step 1 of `SKILL.md`), find the client's question in the selector below, read the 2–4 frameworks it names, and turn each that fits into candidate issues and testable hypotheses. Compare them with your draft tree: a framework hypothesis that no branch covers is a gap (G-03); add it, or say why it is out of scope.
2. **Analysis and slides.** For each kept leaf, the framework's **Steps** become the `workplan.analysis`, its **Inputs** the candidate `sources`, and its **Exhibit** the dummied `workplan.exhibit` and later the slide's archetype.

Frameworks generate hypotheses and analyses. They never replace data: a framework filled in from opinion is still a hypothesis. Do not force a framework onto a problem it does not fit; a scan that rejects most frameworks is normal. Titles state what the framework found, never its name ("Buyer power caps margins in the core segment", not "Five Forces analysis"; B-07).

Record the scan in the spec's `frameworks_scan`, one entry per framework you considered, including the ones you rejected:

```json
"frameworks_scan": [
  {"framework": "Porter's Five Forces", "applies": true, "why": "Entry decision; margins look capped by buyer concentration", "node_ids": ["n1", "n1b"]},
  {"framework": "Experience curve", "applies": false, "why": "Cost is mostly bought-in inputs; volume does not drive it", "node_ids": []}
]
```

## Quick selector

| The client asks | Consider first | Then |
|---|---|---|
| Is this market worth entering? | Industry analysis, Five Forces, entry and exit barriers, life cycle | Competitive analysis, NPV |
| Why are profits falling? | Value drivers (ROIC tree), cost drivers, pricing (price waterfall), ratio analysis | Income statement analysis, Pareto |
| Where should we grow? | Growth-share matrix or nine-box, corporate strategy (Ansoff), segmentation | Industry analysis (profit pools) |
| Why do we lose to competitors? | Competitive analysis, value chain, marketing mix | SWOT as the summary, survey |
| Which customers should we serve? | Segmentation, Pareto, survey | Pricing, cost drivers (cost to serve) |
| Is this investment (or this business) worth it? | NPV (with IRR and payback), ROIC against WACC, SVA | Multiples as a cross-check |
| How should we price? | Pricing models, segmentation, survey | Competitive analysis, regression (elasticity) |
| Are our costs competitive? | Cost drivers, value chain, competitive benchmarking | Experience curve, Pareto |
| Is the business financially sound? | Balance sheet, cash flow statement, ratio analysis | Income statement analysis |
| Are we measuring and steering the right things? | KPIs, mission tree | Mission statement analysis, value drivers |
| Does X drive Y? | Descriptive statistics, regression | Distributions, survey or data request |

## A · Strategy and industry frameworks

### Porter's Five Forces
- **Answers:** How much of the value an industry creates can its players keep, and which force caps it?
- **Use when:** judging an industry's profit potential or an entry. **Not when:** the question is one firm's execution in a known market, or the market boundary is still unclear (define it first).
- **Inputs:** concentration and shares, buyer and supplier concentration, switching costs, substitute price and performance, entries and exits over 5–10 years, industry margins over a cycle. Mostly public (statistics agencies, filings, industry bodies); switching costs from interviews and contracts.
- **Steps:** (1) Fix the boundary: product, customer, geography. (2) For each force (competition among existing players, new entrants, substitutes, buyer power, supplier power) list 3–5 drivers with one sourced fact each. (3) Rate each force low, medium or high from that evidence. (4) Check the ratings against the industry's actual returns over a cycle; strong forces with high returns mean a driver is missing. (5) Name the force that limits profit most and what could change it.
- **Hypotheses it raises:** "Buyer power caps margins: the five largest customers buy more than half of industry volume and can switch within one contract cycle." · "Substitutes are no near-term threat: they cost at least twice as much per unit of performance."
- **Exhibit:** `harvey-ball-table` → `harvey`: one row per force, `rating` 0–4 for its strength, a Verdict column with `status` and the reason. Returns over the cycle as `line-trend` → `line`. Not drawn yet: the five-box diagram (see Chart selection).
- **Pitfalls:** ratings from opinion without data; two industries pooled in one boundary; forces read as fixed when technology or regulation is moving them.

### Industry analysis (structure, size, growth, profit pools)
- **Answers:** How big is the market, how fast does it grow, who holds it, and where does the profit sit?
- **Use when:** sizing an opportunity or framing any market question. **Not when:** the decision does not depend on the market (an internal process fix).
- **Inputs:** market size and growth (statistics agencies, industry bodies; T1/T2), player revenues and shares (filings, industry reports), margins by segment or value-chain step (segment reporting), client sales for a bottom-up check.
- **Steps:** (1) Define the market: product, customer, geography; revenue or volume; nominal or real. (2) Size it two ways, top-down (total × relevant share) and bottom-up (units × penetration × price), and reconcile within the accuracy agreed. (3) Growth over a stated period, split into volume and price where you can. (4) Structure: CR4 (sum of the four largest shares) or HHI (sum of squared shares, in %). (5) Profit pools: profit per segment or step = revenue × margin; compare each step's share of revenue with its share of profit.
- **Hypotheses it raises:** "The serviceable market is under a third of the headline market once firms below minimum size are excluded." · "Distribution earns a larger share of industry profit than of industry revenue."
- **Exhibit:** size and growth `column-time-series` → `column`; shares `bar-ranking` → `bar`, or `marimekko` (segment × player); profit pools `stacked-100` → `stacked_100` with two categories (revenue, profit) and steps as series (only when every step makes a profit; otherwise a `bar-table`); the sizing `calculation-bridge` → `equation` with its `estimate-model` backup (B-13).
- **Pitfalls:** sources with different definitions or years (V-02); a market size from a T3/T4 page (V-03); growth endpoints picked to flatter.

### Industry and product life cycle
- **Answers:** Which stage is the market or product in, and what does that stage reward?
- **Use when:** timing an entry, investment or exit; explaining slowing growth. **Not when:** a new technology is redefining the product (the curve restarts), or the history is too short to see a stage.
- **Inputs:** 10+ years of volume, price and penetration (statistics, industry bodies); entries and exits of competitors; margin trend and product standardization (filings, trade press).
- **Steps:** (1) Plot volume and its growth rate over 10+ years. (2) Read the stage from several signals together: growth, penetration, number of players, price and margin trend, how standard the product is. (3) Name the stage: introduction, growth, shakeout and maturity, decline. (4) State what wins there: product innovation early, scale and cost later, consolidation or harvest in decline. (5) Compare the client's moves with the stage.
- **Hypotheses it raises:** "The category is mature: volume grows slower than GDP while prices have fallen three years running." · "Penetration in the core segment is under half, so growth still comes from new users, not share gains."
- **Exhibit:** `line-trend` → `line` for volume or penetration, the stage read in a takeaway sidebar; `stacked-column` → `stacked_column` for the mix shift between product generations.
- **Pitfalls:** a cyclical dip read as decline; one product's curve applied to the whole industry.

### Entry and exit barriers
- **Answers:** How hard is it to get into and out of the industry, and what does that combination do to returns?
- **Use when:** deciding to enter, judging the threat of entrants, explaining lasting overcapacity. **Not when:** entry is set by a license count (then the question is regulatory).
- **Inputs:** entry: capital to reach minimum efficient scale, licenses, access to channels, switching costs, brands and patents. Exit: specialized assets, long contracts, severance and pension duties, political ties. History of entries and exits. Desk research and interviews.
- **Steps:** (1) List entry barriers and size each in money or time. (2) List exit barriers and size them (write-offs, severance, contract penalties). (3) Place the industry on the entry × exit 2×2 (Porter): low entry, low exit = low but stable returns; low entry, high exit = low and risky returns (the worst case: firms enter in good years and cannot leave in bad ones); high entry, low exit = high and stable returns (the best case); high entry, high exit = high but risky returns. (4) Check the placement against observed entries, exits and margins.
- **Hypotheses it raises:** "A new entrant needs more than two years and more capital than a year of industry profit to reach minimum efficient scale." · "High exit barriers keep loss-making capacity in the market through downturns."
- **Exhibit:** `matrix-2x2` → `matrix`: `x_axis` entry barriers, `y_axis` exit barriers, `quadrant_labels` TL "Low, risky returns", TR "High, risky returns", BL "Low, stable returns", BR "High, stable returns", `focus_quadrant` where the industry sits. Sized barriers in a `bar-table`.
- **Pitfalls:** barriers listed but not sized; ignoring a technology that is removing a barrier.

### Experience curve
- **Answers:** How fast does real unit cost fall as cumulative volume grows, and who gains from it? (BCG)
- **Use when:** cost is driven by repeated production (manufacturing, components, high-volume services); pricing ahead of cost; testing whether a leader's cost lead holds. **Not when:** cost is mostly bought-in inputs, or the design changes too often for volume to accumulate.
- **Inputs:** real (inflation-adjusted) unit cost and cumulative volume per period (client cost data); for the industry, real price as a proxy (public price series).
- **Steps:** (1) Build cumulative volume and real unit cost per period. (2) Fit cost = first-unit cost × cumulative volume^(−b); the progress ratio 2^(−b) is the cost after a doubling as a share of the cost before (80% means 20% lower per doubling). (3) Place competitors by their cumulative volume. (4) Project cost at future volume and test pricing and capacity plans against it.
- **Hypotheses it raises:** "Real unit cost falls by about a fifth with each doubling of volume, so the volume leader's cost lead cannot be closed by price cuts." · "The curve has flattened: the last doubling cut unit cost by half as much as the one before."
- **Exhibit:** `column-time-series` → `column` with one category per doubling ("1x", "2x", "4x", "8x" cumulative volume) and real unit cost as values: this spaces doublings evenly. Competitors as `scatter-bubble` → `scatter`. Not drawn yet: log–log axes.
- **Pitfalls:** nominal costs (inflation hides the curve); scale, technology or input prices read as learning (correlation is not cause); `calc` cannot take logs, so the fitted exponent stays a `derived` point with a `formula` in words.

### Competitive analysis (profiles and benchmarking)
- **Answers:** Who competes with the client, how, and where does the client lead or trail?
- **Use when:** explaining share loss, choosing where to compete, setting targets. **Not when:** the competitor set is undefined (define it from customers' choices first).
- **Inputs:** competitor filings, websites, pricing pages, product documents, job postings, reviews (public); client win/loss records and sales notes; customer interviews; mystery shopping.
- **Steps:** (1) Define the set from the customer's view: whom customers actually consider (win/loss data, interviews). (2) Profile each: offer, target customers, price, channels, cost position, capabilities, financials. (3) Benchmark 4–8 measures on the same definition and period, normalized (per unit, per customer, % of revenue). (4) Find the gaps that explain the outcome, then test whether each gap is cause or symptom.
- **Hypotheses it raises:** "We lose mainly on price below a deal size and on product breadth above it." · "The leader serves small accounts at a lower cost because they buy through self-service."
- **Exhibit:** `bar-table` → `bartable` (a few players × 2–4 measures, the client `highlight`, the median as `benchmark`); `heatmap` → `heatmap` for many players × many measures with `low_is_better`; `dumbbell` for client against peer; `landscape` for who plays where.
- **Pitfalls:** a peer set chosen to flatter; fiscal and calendar years or reported and adjusted figures mixed; private and new entrants left out because they publish nothing.

### SWOT
- **Answers:** On one page, which strengths, weaknesses, opportunities and threats bear on the decision?
- **Use when:** summarizing findings proven elsewhere for a steering committee. **Not when:** as the analysis itself. SWOT is a summary, not an analysis: it produces no facts of its own.
- **Inputs:** the findings of the other analyses, each with its data point or slide.
- **Steps:** (1) Write each entry as a claim with its evidence (a sourced number or a slide reference); drop entries that have none. (2) Keep internal (strengths, weaknesses) and external (opportunities, threats) apart: a market trend is external, the client's readiness for it internal. (3) Keep 3–4 entries per box, ranked by effect on the decision. (4) Cross the boxes into options: strengths that meet opportunities, weaknesses that block them, strengths that defend against threats, weaknesses exposed to threats.
- **Hypotheses it raises:** none of its own. An entry without evidence is a hypothesis to send back to another framework, e.g. "Service is a strength: we beat the peer median on the three measures customers rank highest."
- **Exhibit:** `framework-pillars` → `framework` with `shape: "tiles"`: four `items` with a takeaway `header`, `detail[]`, and `point` + `point_caption` for the evidence; or `text-columns`. The crossed options as `numbered-levers` → `levers`.
- **Pitfalls:** adjectives without data ("strong brand"); one fact in two boxes; listing everything instead of what moves the decision.

### Value chain mapping
- **Answers:** Where along the chain of activities does the client create value and spend cost, against peers and against where industry profit sits? (Porter)
- **Use when:** looking for cost or differentiation sources, make-or-buy choices, where to play along an industry chain. **Not when:** shared costs cannot be allocated to activities with any confidence (use cost drivers by product).
- **Inputs:** cost and headcount by activity (cost centers, activity-based costing); what customers value per activity (interviews, survey); peer cost structures (filings, benchmarks); revenue and margin per industry step (filings).
- **Steps:** (1) Map primary activities (inbound logistics, operations, outbound logistics, marketing and sales, service) and support activities (infrastructure, people, technology, procurement) in the client's own terms. (2) Allocate cost and assets to each so they sum to the total. (3) For each, note what customers value and how the client compares with peers. (4) Flag steps whose cost share exceeds the value they deliver, or where peers differ most. (5) For an industry chain, compare each step's share of revenue and of profit.
- **Hypotheses it raises:** "Outbound logistics takes a larger share of cost than at peers, with no service edge customers value." · "Most industry profit sits in a step the client does not occupy."
- **Exhibit:** `process-flow` → `process` (activities as chevrons, cost share in each step's `footer`, `emphasis` on the step the title names); cost share against peers as `bar-table`; revenue and profit share by step as `stacked-100`. Not drawn yet: the classic diagram with support activities across the top; name them in the sidebar.
- **Pitfalls:** a convenient allocation key that hides the answer; generic activity names that do not match how the client works.

### Cost drivers (driver tree of unit cost)
- **Answers:** What makes unit cost what it is, and which drivers explain the gap to target or to peers?
- **Use when:** costs rose, trail peers, or a cost program is being set. **Not when:** the issue is a one-off (a single contract); explain it directly.
- **Inputs:** cost by line and activity, volumes, rates, hours, utilization, yields, input prices (client P&L, ERP, operations data); peer unit costs (benchmarks, filings).
- **Steps:** (1) Write unit cost as a sum and product of drivers until each leaf is a rate or a quantity (labor cost per unit = wage per hour × hours per unit). (2) Fill each node for two periods, or for the client and a peer; check the leaves recompute the total. (3) Bridge the change or gap leaf by leaf. (4) Separate structural drivers (scale, location, design, complexity) from execution (utilization, yield, productivity). (5) Mark which drivers the client can move, and how fast.
- **Hypotheses it raises:** "More than half the rise in unit cost comes from lower utilization, not higher input prices." · "Product complexity explains most of the conversion-cost gap to the peer."
- **Exhibit:** `issue-tree` → `tree` (`root` with `point` and `operator` "×" or "+", `children` with their points); `waterfall-bridge` → `waterfall` for the bridge; `cost-curve` → `cost_curve` for an industry supply curve (producers as `items`, `width` = capacity, `height` = unit cost, `price_line` = market price).
- **Pitfalls:** a tree whose leaves do not recompute the total; fixed and variable cost mixed while volume moved; peer costs on another definition.

### Value drivers (ROIC and value-driver tree)
- **Answers:** Which operating levers create the most value, and how much is each worth?
- **Use when:** profit or value is falling; ranking improvement levers; linking operations to value. **Not when:** the business has no stable margins or negative invested capital (use NPV or unit economics).
- **Inputs:** income statement and balance sheet (client accounts or filings), cost of capital, operating drivers (price, volume, mix, cost per unit, working capital days, capex).
- **Steps:** (1) Start from value: it rises with growth only when ROIC exceeds WACC. (2) Split ROIC into NOPAT margin × capital turnover (see ROIC below). (3) Split each into operating drivers: price, volume, cost lines as % of revenue, working capital days, fixed assets per dollar of revenue. (4) Size each lever's value from a realistic change (one percentage point of margin, five days of inventory). (5) Rank levers by value and by the client's ability to move them.
- **Hypotheses it raises:** "ROIC fell because capital turnover fell, not margin: invested capital grew faster than revenue." · "Cutting receivable days would free more cash than the planned cost program."
- **Exhibit:** `issue-tree` → `tree` with `operator` "×" and "÷"; each lever's effect on value in `estimate-model` → `model`; levers ranked in `numbered-levers` → `levers` with a value `point` each.
- **Pitfalls:** lever values that overlap summed as if independent; accounting profit treated as value (capital ignored).

### Firm and SBU analysis (BCG growth-share matrix, GE-McKinsey nine-box)
- **Answers:** How should a multi-business company split its resources across units, given their markets and positions?
- **Use when:** setting portfolio priorities across several units. **Not when:** there is one business, or units share so many costs and customers that they cannot be judged apart.
- **Inputs:** per unit: revenue, profit and cash flow (client); market growth and the shares of the unit and its largest competitor (industry reports, filings). For the nine-box, factors and weights agreed with the client.
- **Steps:** (1) Growth-share (BCG): relative market share = the unit's share ÷ the largest competitor's share (for the leader, ÷ the next largest). (2) Market growth for each unit's market over the same period. (3) Split at relative share 1.0 and a stated growth threshold, and read the quadrants: stars (high growth, high share), cash cows (low growth, high share), question marks (high growth, low share), dogs (low, low). (4) Nine-box (GE-McKinsey): score industry attractiveness (size, growth, margins, intensity of competition) and business strength (share, cost position, brand, capabilities), each as a weighted sum of factor scores; place units in a 3 × 3 grid: invest, select, harvest or divest. (5) Check that each unit's cash flow matches its role.
- **Hypotheses it raises:** "The unit we run as a cash cow trails its leader in a flat market." · "Two of five units take most of the investment while earning below the cost of capital."
- **Exhibit:** `scatter-bubble` → `scatter`: `series[0]` relative share, `series[1]` market growth, `series[2]` revenue (bubbles), `quadrant_labels` TL "Question marks", TR "Stars", BL "Dogs", BR "Cash cows" (high share on the right, unlike the classic chart), `focus_quadrant`. Nine-box: the same `scatter` on the two weighted scores; factor scoring in `harvey-ball-table`. Not drawn yet: a log share axis, split lines at chosen thresholds, a 3 × 3 grid.
- **Pitfalls:** a market defined narrowly to make share look high; quadrant names used as strategy without testing cash flows; one year's growth.

### Corporate strategy (Ansoff matrix, portfolio choices, build, buy or partner)
- **Answers:** Where should the company grow, with which products in which markets, and how: build, buy or partner?
- **Use when:** the growth target outruns the core; acquisitions or partnerships are on the table. **Not when:** the core's own performance is the problem; fix that first.
- **Inputs:** core growth outlook (industry analysis), adjacent markets (size, growth), client capabilities, targets and partners (filings, deal databases), cost and time to build (client).
- **Steps:** (1) Size the growth gap: target minus what the core delivers. (2) Place options on the Ansoff matrix: market penetration (existing products, existing markets), product development (new products, existing markets), market development (existing products, new markets), diversification (new, new); risk rises with distance from the core. (3) Score each option on size, growth, fit with capabilities and right to win. (4) For the best options compare build, buy and partner on time, cost, control and risk. (5) Check that the chosen set closes the gap at acceptable risk.
- **Hypotheses it raises:** "Market penetration alone cannot close the gap: the core grows at about half the target rate." · "Buying a player in the adjacent segment reaches scale two years sooner than building, at lower total cost."
- **Exhibit:** `matrix-2x2` → `matrix`: `x_axis` products (existing → new), `y_axis` markets (existing → new), `quadrant_labels` TL "Market development", TR "Diversification", BL "Market penetration", BR "Product development", `items` sized by revenue potential. The gap closed option by option as `waterfall-bridge`; build, buy or partner as `harvey-ball-table`.
- **Pitfalls:** the same growth counted in two options; synergies in a buy case without a basis (B-08); diversification that needs capabilities the client lacks.

### Mission statement analysis
- **Answers:** Does the mission say what the company does, for whom and how it differs, and do its choices match it?
- **Use when:** strategy work starts from a stated purpose, or spending seems out of line with it. **Not when:** the decision is operational; never spend slides on wording.
- **Inputs:** mission and vision text, strategy papers, budget, capex and headcount by area (client); leader interviews.
- **Steps:** (1) Test the text against criteria: customers named, offer named, difference stated, ambition measurable, scope bounded. (2) Compare with where money and people go. (3) Flag the gaps: activities the mission excludes that take resources, and priorities without funding.
- **Hypotheses it raises:** "Less than a fifth of capex goes to the segment the mission names as the priority."
- **Exhibit:** `harvey-ball-table` → `harvey` (criteria rated 0–4, Verdict column); spend by area as `stacked-100`; a proposed rewording as `from-to` → `from_to`.
- **Pitfalls:** judging the wording instead of the choices behind it; leaders' statements taken as proof of alignment.

### Mission tree (mission → objectives → strategies → KPIs)
- **Answers:** How does the mission break into objectives, the strategies that reach them, and the KPIs that show progress?
- **Use when:** turning a strategy into a plan with owners and measures. **Not when:** the mission or objectives are still open.
- **Inputs:** mission, leadership targets, strategy options, current KPI data (client).
- **Steps:** (1) Mission at the root. (2) 3–5 objectives, each measurable and time-bound. (3) Under each, the strategies that reach it, MECE within the objective. (4) Under each strategy, 1–3 KPIs with baseline, target and owner. (5) Check that every strategy has a KPI and every KPI has data.
- **Hypotheses it raises:** "Two of four objectives have no strategy that moves them within the plan period."
- **Exhibit:** `issue-tree` → `tree` (`root` = mission, `children` up to three levels: objectives, strategies, KPIs; `mece_note`); targets in `kpi-big-numbers` → `kpi`.
- **Pitfalls:** objectives without a number or a date; KPIs that count activity instead of outcome.

### KPIs (KPI trees, leading and lagging, targets)
- **Answers:** Which few measures show whether the strategy works, early enough to act?
- **Use when:** designing a scorecard, setting targets, explaining a miss. **Not when:** the data behind a measure is unreliable; fix the data first.
- **Inputs:** current metrics with definitions and history (client BI and finance); peer benchmarks for targets (filings, industry bodies).
- **Steps:** (1) Break the outcome (profit, retention) into a KPI tree whose nodes add or multiply to it. (2) Mark each KPI lagging (reports the result) or leading (moves before it, such as pipeline or first-response time); keep a few of each. (3) Define each one: formula, unit, population, period, source system, owner. (4) Set targets from the baseline, a peer benchmark and the value tree, not round numbers. (5) Test in past data that the leading KPIs predict the lagging ones.
- **Hypotheses it raises:** "First-contact resolution leads retention by a quarter: accounts with low resolution churn more in the next quarter." · "Half the outcomes on the current scorecard have no leading measure."
- **Exhibit:** `issue-tree` → `tree` with `operator`; `kpi-big-numbers` → `kpi` (`items` with `point`, `caption`, `relation`, `drivers[]`); a scorecard across units as `heatmap` with a target or median `benchmark` row.
- **Pitfalls:** too many KPIs; a leading indicator that correlated by chance (test it on a later period); definitions that change between periods.

### Pricing models
- **Answers:** What price captures the value delivered, and where does price leak between list and pocket?
- **Use when:** margin pressure, a launch, discount sprawl. **Not when:** price is fixed by regulation or contract; then the question is terms.
- **Inputs:** invoice-level prices, discounts, rebates, payment terms, freight (client ERP); unit costs; competitor prices (pricing pages, mystery shopping); willingness to pay (survey, interviews); past price changes with volumes.
- **Steps:** (1) Choose the logic: cost-plus (price = unit cost × (1 + markup)), competitive (an index to competitors' prices), value-based (the price of the customer's next-best alternative plus the value of the difference). (2) Build the price waterfall per transaction: list price − on-invoice discounts = invoice price; − off-invoice items (rebates, payment terms, freight, promotions) = pocket price. (3) Plot pocket price against customer size to find the band and the outliers. (4) Price elasticity = % change in quantity ÷ % change in price, from past changes or tests. A price change ΔP (as a fraction) at contribution margin M keeps gross profit flat only if volume changes by −ΔP ÷ (M + ΔP). (5) Design good-better-best tiers when segments value features differently.
- **Hypotheses it raises:** "Pocket price varies more among customers of the same size than across sizes, so discounts are not tied to volume." · "Off-invoice items take more of list price than on-invoice discounts do."
- **Exhibit:** price waterfall `waterfall-bridge` → `waterfall` (`sort: "none"`); pocket price band `scatter-bubble` → `scatter` with outliers in `highlight`; tiers `comparison-table` → `comparison`; the effect of a price move `estimate-model` → `model` with elasticity as a ranged driver.
- **Pitfalls:** elasticity read from price changes that coincided with promotions or a competitor's move; one average pocket price across segments that behave differently; cost-plus that ignores willingness to pay.

### Marketing mix (4Ps, 7Ps)
- **Answers:** Is the offer (product, price, place, promotion; for services also people, process, physical evidence) consistent and competitive for the target segment?
- **Use when:** explaining lost share in a segment; launching or repositioning. **Not when:** the target segment is not chosen yet (segment first).
- **Inputs:** product range, prices, channel coverage, promotion spend (client); the same for competitors (websites, mystery shopping); customer ratings by element (survey, reviews).
- **Steps:** (1) Fix the target segment. (2) For each P, describe the client's choice and the strongest competitor's. (3) Rate each against what the segment values (importance × performance from a survey). (4) Find the inconsistencies (a premium price in a discount channel) and the gaps that matter most to the segment.
- **Hypotheses it raises:** "We match competitors on product but lose on place: we reach fewer of the channels the segment buys in." · "Time to first response, not price, is our largest gap for the segment."
- **Exhibit:** `harvey-ball-table` → `harvey` (Ps × client and competitors, Verdict column); importance against performance as `bar-table`; `text-columns` with one P per column.
- **Pitfalls:** ratings from inside the company instead of from customers; Ps judged one at a time when the point is how they fit.

## B · Analysis tools

### Pareto (80/20)
- **Answers:** Which few units (customers, products, causes) account for most of the outcome?
- **Use when:** focusing effort; spotting concentration risk; trimming a tail. **Not when:** the outcome is spread evenly, or the head and tail cannot be treated differently.
- **Inputs:** unit-level outcome data for one period (client sales, cost, defect or ticket data).
- **Steps:** (1) Choose the unit and the outcome that matters (gross profit, not revenue, when cost to serve differs). (2) Sort descending and compute each unit's cumulative share. (3) Read the share of units that gives 80% of the outcome (or the outcome share of the top 20%). (4) Compare head and tail on other measures: margin, growth, cost to serve. (5) Repeat for another period to see whether the head is stable.
- **Hypotheses it raises:** "Fewer than a quarter of products earn four-fifths of gross profit, and the tail costs more to serve per unit."
- **Exhibit:** `bar-ranking` → `bar` with an `outline` around the head (its `label` names the group), the head's cumulative share as a derived data point in the sidebar; or `panels` (`widths: [2, 1]`) with the ranking and a cumulative `line`. The head's share alone as `donut`. Not drawn yet: bars with a cumulative line on one chart.
- **Pitfalls:** ranking on revenue when profit tells another story; pooling units that behave differently (wholesale and retail customers) in one ranking.

### Data-gathering techniques
- **Answers:** Where will the evidence for each leaf come from, and what bias does each route carry?
- **Use when:** writing the workplan's `sources` for every leaf. **Not when:** never skip it; an unplanned source is how weak numbers get in.
- **Inputs:** the leaf's hypothesis and what would prove or kill it.
- **Steps:** (1) For each leaf, name the number that would confirm or refute it. (2) Pick the cheapest route that can produce it without bias (table below). (3) Use two routes for any number in a title (V-06). (4) Record sources as you go (V-01 to V-04); quotes need a `source_id` like numbers do.
- **Hypotheses it raises:** feasibility claims, e.g. "The client's CRM holds lost-deal reasons for enough deals in the past year to rank them."
- **Exhibit:** none of its own; the evidence lands in the leaf's exhibit. Interview findings go to `quote-interview`; survey answers to `survey-bars`.
- **Pitfalls:** searching only for evidence that confirms the hypothesis (search for what would refute it too); interviewing only people the client picks.

| Technique | Fits when | Main bias |
|---|---|---|
| Desk research | Market size, structure, peer financials, regulation | Stale or redefined figures; T3/T4 pages repeating each other (V-03) |
| Data request (client) | Internal performance, costs, customers, transactions | Definitions differ by system and period; closed accounts deleted (survivorship) |
| Interviews (staff, customers) | Why something happens; new hypotheses | Small hand-picked samples; people say what they think you want to hear |
| Expert calls | Industry practice, structure, rough sizing | One confident view; the expert's own interests; hard to verify |
| Surveys | The share of a population that does or thinks something | Sample frame and nonresponse; question wording; stated vs actual behavior |
| Observation | How work is actually done: steps, times, hand-offs | People act differently when watched; few sites |
| Mystery shopping | The offer, price and service as a customer meets them | Few visits; the shopper's own judgment |
| Web and API data | Prices, listings, reviews, job posts at scale | Who is online is not everyone; bots and duplicates; site terms of use |

### Survey design process
- **Answers:** How do we measure what a population does or thinks, with a known margin of error?
- **Use when:** the number exists only in people's heads (needs, intentions, satisfaction) or no record covers the population. **Not when:** records already hold the behavior (use them); or the decision needs no more precision than a few interviews give.
- **Inputs:** the hypotheses to test, a sample frame (client customer list, panel, public register), budget for completes.
- **Steps:** (1) **Objective:** the decision and the 3–5 numbers the survey must produce; each question maps to a hypothesis. (2) **Population and sample frame:** who exactly, the list you draw from, and who that list misses; random sample or quotas. (3) **Questionnaire:** neutral wording (not "How much do you value our fast service?"), one idea per question, balanced scales, behavior before attitudes, screeners first, answer order randomized. (4) **Pilot** with a handful of respondents: do they understand each question, how long does it take, does the routing work? (5) **Field:** track response by segment; remove speeders and straight-liners. (6) **Weight and analyze:** weight to known population shares (size, region), then report n, base, wording and margin of error.
- **Sample size and margin of error** (95%, simple random sample, a share p): margin = 1.96 × √(p × (1 − p) ÷ n), largest at p = 0.5: about ±4.9 percentage points at n = 400 and ±3.1 at n = 1,000. Needed n for margin e: 1.96² × p × (1 − p) ÷ e², about 385 for ±5 percentage points. Subgroups have their own n and wider margins; weighting widens them further.
- **Hypotheses it raises:** "Most buyers in the segment would switch for a faster delivery promise at today's price." · "Stated willingness to pay is above what buyers paid in their last purchase."
- **Exhibit:** `survey-bars` (respondent shares, n and population in the source name); segments × questions as `heatmap`; open answers as `quote-interview`.
- **Pitfalls:** leading or double questions; response bias (social desirability, agreeing by default, nonresponse, recall); a margin of error quoted for an opt-in panel, which has none in the strict sense.

### Customer and market segmentation
- **Answers:** Which groups of customers differ in what they need and what they are worth, and which should the client serve?
- **Use when:** one offer fits nobody well; targeting, pricing or sales coverage decisions. **Not when:** segments would not change any action.
- **Inputs:** transactions and CRM data (client), a needs survey, firmographic or demographic data (public statistics), cost to serve.
- **Steps:** (1) Choose the basis by the decision: needs-based (what they want; for product and message), behavior-based (how they buy and use; for channels), value-based (revenue, margin, lifetime value; for coverage and service levels), demographic or firmographic (who they are; for finding and reaching them). (2) Build segments by rules or by clustering survey or behavior data; aim for 4–7. (3) Profile each: size, growth, value, needs, client share. (4) Test each segment: measurable (you can count it), substantial (big enough to pay off), accessible (a channel reaches it), actionable (you would serve it differently); and the segments must differ from each other. (5) Pick targets on size × attractiveness × right to win.
- **Hypotheses it raises:** "Small high-frequency buyers are under-served: they value speed over price, and our share among them is half our average."
- **Exhibit:** `marimekko` → `marimekko` (segments as columns, `width` = segment size, `cells` = shares by player or need, `highlight`); `heatmap` (segments × attributes); `scatter-bubble` → `scatter` (size against growth or margin, bubbles = revenue, `quadrant_labels`).
- **Pitfalls:** demographic segments that do not differ in needs or behavior; clusters that change with each run (test stability); one average across segments that behave differently.

## C · Statistics

### Descriptive statistics
- **Answers:** What is typical, how much do values vary, what shape do they take, and which measures move together?
- **Use when:** summarizing any dataset before modeling or charting. **Not when:** n is tiny; then show the values themselves.
- **Inputs:** record-level data (client exports, survey files, public microdata) with its definitions, period and population.
- **Steps:** (1) Define unit, population and period; clean duplicates, missing values and unit errors, and record what you dropped. (2) **Location:** mean (sum ÷ n), median (the middle value), mode (the most frequent; for categories). The median is the honest choice for skewed data or outliers (prices, incomes, deal sizes, time to close): there the mean describes no typical case. Show both when they differ. (3) **Spread:** range (max − min; one outlier moves it), interquartile range (Q3 − Q1, the middle half), standard deviation (typical distance from the mean, for roughly symmetric data), coefficient of variation (SD ÷ mean; compares spread across scales, positive data only). (4) **Shape:** skew (mean above median means a long right tail), kurtosis (heavy tails: more extreme values than a normal), outliers (beyond 1.5 × IQR outside the quartiles); check each, fix errors, keep real ones and say so. (5) **Association:** Pearson correlation r with n and a 95% confidence interval (z = atanh(r); z ± 1.96 ÷ √(n − 3); back with tanh); Spearman rank correlation for skewed or ordinal data; cross-tabs with row or column shares for two categorical variables.
- **Hypotheses it raises:** "A few large deals pull the average up: the median deal is under half the mean." · "Accounts with longer delivery times churn more: the rank correlation is positive and its interval excludes zero."
- **Exhibit:** `bar-table` → `bartable` (median and IQR per group, a text column for n); a histogram as a `column` chart; association as `scatter`; cross-tabs as `data-table`.
- **Pitfalls:** the mean of skewed data in a title; pooling groups that behave differently (a pooled trend can reverse the trend inside every group); statistics compared across different periods or definitions.

### Distributions
- **Answers:** What shape do the values follow, and so which summaries and tests fit?
- **Use when:** choosing a summary, setting thresholds, planning for extremes. **Not when:** a few dozen values or fewer; the shape is noise.
- **Inputs:** record-level data.
- **Steps:** (1) Draw the histogram: equal-width bins, roughly √n of them (5–15), labeled as ranges ("0–10"). (2) Compare with common shapes. **Normal:** symmetric; about 68% within one SD of the mean, 95% within two. **Skewed:** a long tail on one side; most money values skew right. **Lognormal:** the log of the value is normal; typical of prices, incomes, firm and deal sizes; summarize with the median. **Poisson:** counts of events per period; mean equals variance; a variance well above the mean means events cluster. (3) Test the fit: mean against median, a histogram of the logs, variance against mean for counts. (4) Pick summaries and tests that fit the shape (medians and rank methods for skewed data). Two peaks usually mean two populations: split them.
- **Hypotheses it raises:** "Claim sizes are lognormal: a few large claims carry most of the cost, so they need their own process."
- **Exhibit:** histogram as `chart_type: "column"` with bins as `categories` and counts or shares as points (`message_type` frequency); each bin count is a data point whose `locator` names the file and filter. Two groups compared as two series on one set of bins.
- **Pitfalls:** bins chosen to create or hide a pattern; normal assumptions applied to money values; a mixture of two groups read as one skewed shape.

### Regression
- **Answers:** How much does an outcome move with each factor, holding the others fixed, and how sure are we?
- **Use when:** sizing a driver (price on volume, delivery time on repeat orders) with enough observations, or testing which factors matter. **Not when:** observations are few for the number of factors; or the question is causal and nothing rules out reverse causation or a common driver (run a test, or write "is associated with").
- **Inputs:** record-level data with the outcome and the factors for the same units and period (client data, public panels).
- **Steps:** (1) Write the hypothesis and the specifications before running anything: outcome, factors, controls, form (logs for skewed money values). (2) Run the simple regression (y = a + b × x), then the multiple ones; log every specification you run, not only the one that agrees. (3) Report for each: n, coefficients with 95% confidence intervals, R² (adjusted R² for multiple). (4) Robustness: does each coefficient keep its sign and rough size across specifications, subsamples and periods? Check residuals, high-leverage points and factors that move together. (5) When many factors are tested, correct for multiple comparisons: Bonferroni (test each of m at α ÷ m) or Benjamini–Hochberg (rank the m p-values; the largest k with p(k) ≤ k ÷ m × q and all below it count). (6) Before any causal word, check reverse causation (does y drive x?) and omitted variables (what drives both?).
- **Hypotheses it raises:** "Each extra day of delivery time is associated with lower repurchase, after order size and region, in every specification." · "Discount depth has no measurable effect on volume once seasonality is controlled for."
- **Exhibit:** simple: `scatter-bubble` → `scatter` with `trendline: true`, slope, interval and n in the sidebar. Multiple: `bar-table` (a bar column for the coefficients, a text column for each interval); intervals as `dumbbell` (`from` = low, `to` = high); every specification in a `data-table` in the appendix.
- **Pitfalls:** reporting the one specification that agrees; correlation read as cause; R² read as importance; extrapolating outside the data's range.

### Reporting standard

Every statistic on a slide shows its companions on the slide or in the workbook. Numbers written in text (n, interval bounds, R²) need data points too (Step 2 of `SKILL.md`).

| Statistic | Show with it |
|---|---|
| Mean or median | n, population, period; both when they differ; quartiles or IQR with the median |
| Share of respondents | n and base, population and frame, question wording, field dates, margin of error |
| Standard deviation, CV | n, unit, whether outliers were removed |
| Correlation | method (Pearson or Spearman), n, 95% interval, period; never "drives" |
| Regression coefficient | n, 95% interval, specification and controls, R², how many specifications were run and whether the sign held |
| p-value | the test, how many tests were run, the correction used |
| Growth rate | start and end period, nominal or real, annual or total |
| Forecast or estimate | `estimate: true`, `assumptions`, the basis on the slide (B-08); ranges if built on 3+ inputs (B-13) |

## D · Financial analysis

Rules for every entry in this group:
- Every calculated number (margin, ratio, multiple, NPV) is a `derived` data point with `derived_from`, `formula` and `calc`; the workbook turns `calc` into a live Excel formula.
- `calc` takes data point ids, numbers, + − × ÷ and parentheses only. Build discount factors as a chain (df1 = 1 ÷ (1 + r), df2 = df1 ÷ (1 + r)). A value that needs a power, root or log (a multi-year growth rate, a fitted curve) keeps `derived_from` and a `formula` in words; check.py warns that it has no live formula.
- Projections, valuations and uplifts are estimates: `estimate: true`, every assumption in `assumptions`, and the basis on the slide (B-08). An estimate on 3 or more inputs gets an `estimate-model` backup with a `range` on each driver (B-13).
- Same definition everywhere (V-02): fiscal or calendar year, reported or adjusted, currency, lease accounting. Client numbers carry a `locator` (file, sheet, row).
- When you divide a flow (income statement) by a stock (balance sheet), use the average of opening and closing balances.

### Core financial statements and how they link
- **Answers:** What did the business earn, what does it own and owe, and where did its cash come from and go?
- **Use when:** any question that touches profit, cash or value. **Not when:** a pure market question with no company in scope.
- **Inputs:** 3–5 years of all three statements with notes (client accounts; filings for public peers).
- **Steps:** (1) Income statement: revenue minus costs gives profit over a period. (2) Balance sheet: assets = liabilities + equity at a date. (3) Cash flow statement: operating, investing and financing cash over the period. (4) Check the links: net income adds to retained earnings and starts operating cash flow; depreciation lowers PP&E and is added back in cash flow; changes in working capital show in operating cash flow; capex adds to PP&E; borrowing and repayment move debt and financing cash; closing cash equals balance sheet cash. (5) Reconcile before analyzing; a gap means a missing item or a restatement.
- **Hypotheses it raises:** "Profit growth has not turned into cash: operating cash flow trailed net income for three years."
- **Exhibit:** see the next entry; full statements go in a `data-table` in the appendix.
- **Pitfalls:** restated and original figures mixed; one-off items treated as recurring.

### Graphical representation of financials
- **Answers:** Which exhibit carries which financial message?
- **Exhibit:** trend of one measure: `line-trend` → `line`, or `column-time-series` → `column` for 8 periods or fewer · mix (revenue by segment, cost structure): `stacked-column` → `stacked_column` or `stacked-100` → `stacked_100`; one share: `donut` · bridge from one position to another (profit last year to this year, revenue to net income, EBITDA to free cash flow, price-volume-mix): `waterfall-bridge` → `waterfall` · client against peers on several ratios: `bar-table` or `heatmap` with a median `benchmark` row · each line at two points (this year and last, client and peer): `dumbbell` · how an estimate is built: `calculation-bridge` → `equation`; which inputs move it: `estimate-model` → `model`.
- **Pitfalls:** a value axis that does not start at zero on a column chart; money and percentages on one chart (split them into `panels`).

### Balance sheet analysis
- **Answers:** Is capital used well, and is the company financially sound?
- **Use when:** cash or debt strain, working capital, asset intensity, due diligence. **Not when:** the question is only about growth or margin.
- **Inputs:** period-end balance sheets and notes on leases, pensions and provisions (client, filings); aging of receivables and inventory (client).
- **Steps:** (1) Common-size: each line as % of total assets. (2) Working capital: DSO, DIO, DPO and the cash conversion cycle (ratio table below), over time and against peers. (3) Asset intensity: net PP&E ÷ revenue; asset age as accumulated depreciation ÷ gross PP&E. (4) Capital structure and liquidity: net debt, net debt to EBITDA, current and quick ratios. (5) Quality: goodwill share, overdue receivables, off-balance-sheet obligations.
- **Hypotheses it raises:** "Inventory days rose while sales were flat, tying cash up in slow-moving stock." · "Assets are old: accumulated depreciation is over two-thirds of gross PP&E, so a capex catch-up is coming."
- **Exhibit:** structure as `stacked-100`; working capital days against peers as `bar-table`; this year against last as `dumbbell`.
- **Pitfalls:** period-end balances in a seasonal business (average them); peers on different lease accounting.

### Income statement analysis
- **Answers:** Where does profit come from, and why did it change?
- **Use when:** margins moved, growth slowed, or results need explaining. **Not when:** cash, not profit, is the issue (start from the cash flow statement).
- **Inputs:** income statements by period and segment, price and volume data, FX rates, acquisition dates (client accounts, filings).
- **Steps:** (1) Common-size: each line as % of revenue. (2) Split revenue growth into price, volume, mix, FX and acquisitions; report organic growth. (3) Bridge margin from one period to the next, line by line. (4) Separate one-off items and reconcile adjusted to reported profit. (5) Segment view: revenue and margin by unit, product, region.
- **Hypotheses it raises:** "Organic growth is under half of reported growth; acquisitions and FX carry the rest." · "Gross margin fell on mix: low-margin products grew faster while prices held."
- **Exhibit:** margin bridge and price-volume-mix as `waterfall-bridge`; revenue by segment as `stacked-column`; margins over time as `line-trend`.
- **Pitfalls:** "adjusted" profit that excludes recurring costs; periods of different length compared.

### Cash flow statement analysis
- **Answers:** Does profit turn into cash, and what does the business spend its cash on?
- **Use when:** funding needs, dividend or debt capacity, quality of earnings. **Not when:** the statements cannot be reconciled yet (do that first).
- **Inputs:** cash flow statements with the capex split and working capital lines (client, filings).
- **Steps:** (1) Split into operating, investing and financing cash flow. (2) Free cash flow = operating cash flow − capex; for valuation use unlevered free cash flow = NOPAT + depreciation and amortization − capex − increase in net working capital. (3) Cash conversion = free cash flow ÷ net income. (4) Bridge EBITDA to free cash flow: taxes, working capital, capex, interest. (5) Uses of cash: maintenance and growth capex, acquisitions, dividends, buybacks, debt repayment.
- **Hypotheses it raises:** "Working capital absorbs most of the cash the business earns, so growth needs outside funding."
- **Exhibit:** EBITDA to free cash flow as `waterfall-bridge`; uses of cash over years as `stacked-column`.
- **Pitfalls:** operating cash taken for free cash; a one-time working capital release (stretched payables, factoring) read as an improvement.

### Ratio analysis
- **Answers:** How does the company compare over time and with peers on profitability, efficiency, liquidity and leverage?
- **Use when:** a first diagnostic, or to locate which part of the business moved. **Not when:** peers report on definitions you cannot align.
- **Inputs:** the three statements for 3–5 years (client); the same for peers (filings).
- **Steps:** (1) Pick the ratios the question needs, not all of them. (2) Compute them on one definition across years and peers. (3) Compare the trend and the gap to the peer median. (4) Explain each gap with a tree; for equity returns: ROE = net margin × asset turnover × equity multiplier (average total assets ÷ average equity).
- **Hypotheses it raises:** "Our return on equity matches peers only because of higher leverage; margin and turnover both trail."
- **Exhibit:** `bar-table` (ratios as columns, client `highlight`, median `benchmark`); `heatmap` with days and leverage in `low_is_better`; one ratio over time as `line-trend`.
- **Pitfalls:** EBITDA with and without lease costs mixed; period-end against average balances; a good ratio for a bad reason (payable days up because bills go unpaid).

| Group | Ratio | Formula |
|---|---|---|
| Profitability | Gross margin | gross profit ÷ revenue |
| | Operating (EBIT) margin | EBIT ÷ revenue |
| | Net margin | net income ÷ revenue |
| | Return on equity (ROE) | net income ÷ average shareholders' equity |
| | Return on assets (ROA) | net income ÷ average total assets |
| Efficiency | Asset turnover | revenue ÷ average total assets |
| | Days sales outstanding (DSO) | accounts receivable ÷ revenue × 365 |
| | Days inventory outstanding (DIO) | inventory ÷ cost of goods sold × 365 |
| | Days payables outstanding (DPO) | accounts payable ÷ cost of goods sold × 365 |
| | Cash conversion cycle | DSO + DIO − DPO |
| Liquidity | Current ratio | current assets ÷ current liabilities |
| | Quick ratio | (current assets − inventory) ÷ current liabilities |
| Leverage | Net debt to EBITDA | (total debt − cash) ÷ EBITDA |
| | Interest coverage | EBIT ÷ interest expense |

### Multiples analysis
- **Answers:** What is the company worth relative to comparable companies or deals?
- **Use when:** a quick valuation range, a check on a DCF, a deal price. **Not when:** no real peers exist, or peers differ so much in growth and returns that the multiple mostly reflects those.
- **Inputs:** share prices, shares outstanding, debt, cash, minority interests (filings, market data); EBITDA, sales, earnings (filings; forecasts for forward multiples); deal values (announcements).
- **Steps:** (1) Enterprise value (EV) = equity market value + debt + preferred stock + minority interests − cash. (2) Compute EV ÷ EBITDA, EV ÷ sales and P/E = share price ÷ earnings per share. (3) Peer set rules: same business model and end markets; similar growth, margins and size; one period for all (trailing twelve months or next year, aligned to the same year-end); one accounting basis; every exclusion stated with its reason. (4) Use the median and quartiles, not the mean. (5) Apply the range to the client's metric and cross-check with NPV.
- **Hypotheses it raises:** "The client's discount to peers is fully explained by its lower growth."
- **Exhibit:** the multiple per peer as `bar-ranking` with the median as `benchmark`; growth or ROIC against the multiple as `scatter` with `trendline: true`; the full peer set with every input as `data-table` in the appendix.
- **Pitfalls:** an EV multiple on an equity metric (EV ÷ net income); peers picked to support a price; trailing and forward multiples in one median.

### Return on invested capital (ROIC)
- **Answers:** How much operating profit does each dollar of capital earn, and does it beat the cost of capital?
- **Use when:** judging performance across units or peers; explaining value. **Not when:** invested capital is tiny or negative (asset-light models); use cash flow measures.
- **Inputs:** income statement, balance sheet, tax notes (client, filings); WACC inputs (market data).
- **Steps:** (1) NOPAT = EBIT × (1 − operating cash tax rate). (2) Invested capital = operating working capital + net PP&E + other operating assets net of operating liabilities; equivalently debt + equity − excess cash and non-operating assets. Show it with and without goodwill. (3) ROIC = NOPAT ÷ average invested capital. (4) ROIC tree: ROIC = NOPAT margin (NOPAT ÷ revenue) × capital turnover (revenue ÷ invested capital), then cost lines as % of revenue and capital lines per dollar of revenue. (5) Spread = ROIC − WACC; economic profit = invested capital × spread. WACC = E ÷ (D + E) × cost of equity + D ÷ (D + E) × cost of debt × (1 − tax rate); cost of equity is often set by CAPM: risk-free rate + beta × market risk premium.
- **Hypotheses it raises:** "Returns fell below the cost of capital because of acquisitions: ROIC without goodwill held steady."
- **Exhibit:** `issue-tree` → `tree` with `operator` "×"; ROIC against WACC over time as `line-trend` (two lines); peers as `bar-table`.
- **Pitfalls:** excess cash left in invested capital; one year's ROIC in a cyclical business; peers compared with and without goodwill.

### Net present value (NPV)
- **Answers:** Is an investment worth more than it costs, given the timing and risk of its cash flows?
- **Use when:** any investment, launch or acquisition with forecastable cash flows. **Not when:** the options are small and reversible (a pilot decides faster).
- **Inputs:** incremental cash flows (client plan), discount rate inputs (market data), drivers with low and high values.
- **Steps:** (1) Forecast incremental free cash flows CF_t, with the project minus without it, for N years. (2) Discount rate r = the WACC for the project's own risk. (3) Terminal value at year N as a growing perpetuity: TV = CF_N × (1 + g) ÷ (r − g), with g below r and below long-run nominal growth. (4) NPV = Σ CF_t ÷ (1 + r)^t for t = 0 to N, plus TV ÷ (1 + r)^N. (5) Companions: IRR (the rate at which NPV = 0; misleading for cash flows that change sign more than once or projects of different size) and payback (years until cumulative cash flow turns positive; ignores everything after). (6) Sensitivity: r, g, volume, price, margin, timing; find the value at which NPV turns negative.
- **Hypotheses it raises:** "The project pays only if volume reaches two-thirds of plan by year three." · "Most of the value sits in the terminal value, beyond the plan period."
- **Exhibit:** the headline as `calculation-bridge` → `equation`; `estimate-model` → `model` with ranges on r, g and the volume drivers; annual cash flows as `column-time-series`; value by component as `waterfall-bridge`.
- **Pitfalls:** sunk costs included; nominal cash flows with a real rate (or the reverse); a terminal value that carries the case unseen.

### Shareholder value analysis (SVA)
- **Answers:** How much shareholder value does a strategy create, and which value drivers create it? (Rappaport)
- **Use when:** comparing strategies or plans by value; linking targets to value. **Not when:** cash flows cannot be forecast with any confidence.
- **Inputs:** base-year sales, the seven drivers by year, debt and non-operating assets (client plan, filings).
- **Steps:** (1) Set the seven value drivers: sales growth, operating profit margin, cash tax rate, working capital investment and fixed capital investment (each per dollar of incremental sales), cost of capital, and value growth duration (the years the business earns above its cost of capital). (2) Each year: sales = prior sales × (1 + growth); operating profit = sales × margin; free cash flow = operating profit × (1 − cash tax rate) − incremental fixed capital − incremental working capital. (3) Corporate value = present value of free cash flow over the value growth duration + present value of the residual value (commonly the last year's after-tax operating profit ÷ cost of capital, so later growth earns only its cost) + marketable securities and non-operating investments. (4) Shareholder value = corporate value − debt. (5) SVA of a strategy = value with it − value of the current plan; rank the drivers by how much a realistic change moves it.
- **Hypotheses it raises:** "Faster growth destroys value at the planned margin: the extra investment earns less than its cost of capital."
- **Exhibit:** `estimate-model` → `model` (the seven drivers with ranges, tornado of value); current plan to strategy value by driver as `waterfall-bridge`; the headline as `calculation-bridge`.
- **Pitfalls:** a long value growth duration that flatters the plan; working capital counted in both margin and investment.

## Chart selection

The message picks the chart (G-05). Map the chart a user or a source names to the skill's archetypes:

| Chart named | Message it carries | Archetype → body kind | Note |
|---|---|---|---|
| Bar | Simple comparison, ranking | `bar-ranking` → `bar` (one series) | Sorted descending by default; `highlight` the item the title names; `benchmark` adds a dashed last bar; `outline` or `marks` point at a group |
| Bar | Multiple comparison | `bar` with 2–5 series, or `bar-table` → `bartable` | Grouped bars share one scale; `bar-table` gives each measure its own; `dumbbell` for two values per item |
| Bar | Frequency of categories | `bar-ranking` → `bar`; `survey-bars` for answers | Count or share per category |
| Column | Simple comparison, ranking | `column` | Few items with short names (long names read better as `bar`); only `bar` sorts itself, so order the `categories` yourself |
| Column | Multiple comparison | `column` with 2–5 series, `stacked-column` → `stacked_column` | Grouped when parts compare, stacked when the total matters |
| Bar or column | Trend | `column-time-series` → `column` (8 periods or fewer), `line-trend` → `line` beyond | Time runs left to right: never put periods down a bar chart; `benchmark` draws a line on column charts |
| Column | Frequency distribution | `column` of bins (histogram) | Equal bins labeled as ranges; see Distributions |
| Pie | A whole and its parts; a percentage or fraction | `donut` → `donut` (1–4 shares); `stacked-100` → `stacked_100` for 3+ parts of one whole | The skill draws donuts, not pies: slice angles are hard to compare, so each donut shows one share against the rest with the value in the center |
| Flow chart | Process or sequence | `process-flow` → `process` | Linear steps; a gate per step in `footer`; branches: see below |
| Tornado | Two measures compared item by item; which inputs move an estimate | `bar-table` → `bartable` with two `bar` columns, rows sorted by the first; `estimate-model` → `model` | The only tornado drawn is the sensitivity inside `estimate-model` |
| Correlation | Two measures move together | `scatter-bubble` → `scatter` | `series[0]` = x, `series[1]` = y; `trendline: true`; r and n in the sidebar |
| Interaction | The effect of one factor depends on another | multi-series `line` (factor A on the x axis, one line per level of B), or `panels` with the same chart per level (A-10) | Parallel lines mean no interaction; crossing or diverging lines mean one |
| Structure | Parts, causes, reporting lines | `issue-tree` → `tree`; `org-chart` → `org` | `operator` on tree nodes when the parts add or multiply |
| Waterfall | Change from one position to another | `waterfall-bridge` → `waterfall` | First and last bars are totals; `sort: "none"`; a chain of + and − belongs here, not in an `equation` (B-13) |
| Prioritization | Options against the client's criteria | `harvey-ball-table` → `harvey`; `comparison-table` → `comparison`; `matrix-2x2` → `matrix` | Criteria and weights from the success criteria; the weighted score is a derived `point` whose `calc` sums weight × score (weights and scores as data points); Verdict with `status`; `highlight` the recommended row |
| Chevron | High-level plan, events, sequence | `process-flow` → `process` (a pentagon, then chevrons) | `emphasis` on the decisive step; `timeline-roadmap` when dates matter |
| Gantt | Who does what, when | `timeline-roadmap` → `timeline` | `periods`, `rows[]` with `bars[]` (`start`, `end`, `label`, `emphasis`), `milestones[]` |

**Not drawn yet** (use the workaround; do not fake the chart with shapes):
- **Five Forces diagram.** `harvey-ball-table` with one row per force (strength 0–4, Verdict with `status`), or `framework-pillars` with `shape: "tiles"` and one takeaway tile per force.
- **Pareto bars with a cumulative line.** `bar-ranking` with an `outline` around the head; or `panels` (`widths: [2, 1]`) holding the ranking and a cumulative `line`.
- **Log-scale axes** (experience curves, growth-share matrices). Experience curve: a `column` per doubling of cumulative volume. Growth-share: a linear `scatter` with "linear scale" in `x_label`; when shares span more than about tenfold, a `bar-table` of share, growth and revenue instead.
- **Split lines at chosen values** (relative share 1.0, a growth threshold, a nine-box's thirds). The `scatter` splits at the averages; name the threshold in the sidebar, or use `matrix-2x2` with scored positions.
- **Box plots, error bars and confidence intervals.** `dumbbell` with `from` = 25th and `to` = 75th percentile per group (or the lower and upper bound per estimate), the median or point estimate in the sidebar or a `bar-table` text column.
- **Branching flow charts.** `issue-tree` for decision branches; or `process-flow` for the main path with each branch condition in a step's `footer`.
- **Two value axes** (bars with a line on a second axis). `panels` with two charts on the same categories.

## Communication principles

The skill's steps follow the classic sequence (Minto for structure, Zelazny for charts):
1. **Do the research and analysis:** Step 2 of `SKILL.md`, or Steps 4–5 of `deep-deck.md`; every leaf ends with a verdict (T-04).
2. **Structure the storyline:** governing thought → executive summary → titles → bodies, the pyramid (G-04); the issue tree's level-1 branches become sections (T-01).
3. **Tell the story in topic sentences and a storyboard:** action titles are the topic sentences (B-01, B-07); the ghost deck is the storyboard. Read the titles alone, in order, before any body is built (G-01).
4. **Show the story:** every body proves its title and nothing else (B-01, G-02, B-03); one chart, one message (G-05).

Chart routing in `archetypes.md` rests on Zelazny's five comparisons: component (share of a whole), item (ranking), time series (change over time), frequency distribution (how many fall in each range) and correlation (two measures moving together), plus structure and argument. Name the comparison in the title first; the archetype follows.
