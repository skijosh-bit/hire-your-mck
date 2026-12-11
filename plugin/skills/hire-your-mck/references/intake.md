# Intake: the client's questions, hypotheses, data and colours

Run this at Checkpoint 1 of every `deck_detailed` and `deck_deep` (in `single_slide` and `deck_flow`, ask only for the key question). Record the answers in `intake` (`spec-guide.md`); `check.py` tests them with K-01 to K-03 and K-07.

## Why push for it

The user knows what no search will find: the question they really need answered, what they already believe, what sits in their own systems, and how their numbers are produced. Getting it at the start costs one message. Finding it out after the deck is built (a metric defined differently from how the deck read it, a driver that turns out to be an effect) costs the storyline.

So ask for it plainly, and say why. This is the one place the skill asks the user to write answers rather than pick options: offer your drafts as the starting point, and make editing them the easy path. If the user declines, record it in `intake.declined` and go on with your drafts.

## 1. Key questions (K-01)

- **Primary question:** the one question the deck must answer, as a decision ("Should we…", "How do we…", "Why has…"). Offer 2–3 drafts from the brief.
- **Secondary questions:** 2–5 questions the primary one depends on. In a deep deck they become the section questions.
- Ask: "Use my drafts · I'll edit them (Recommended) · I'll write my own". Record `origin`: `user`, `skill` or `both`.

## 2. The hypotheses the user already holds (K-02)

- Ask: "What do you already think is going on, and why?" Record each answer as a hypothesis with `origin: "user"`.
- Then add alternatives: for each user hypothesis, at least one competing explanation: the opposite, a different cause of the same symptom, or what a framework in `frameworks.md` suggests. Record them with `origin: "skill"` or `"framework"`.
- Tell the user: "I'll test your N hypotheses alongside M others." Their view is evidence about where to look, never the limit of the search and never a search query (`research-hygiene.md`).
- Every hypothesis ends with a verdict: `confirmed`, `revised` or `refuted` (in a deep deck, through its issue-tree node's `finding`).

## 3. Every data source they have or could get (K-03)

Ask as a multi-select of categories, then ask for the detail of each one picked:

| Category | Examples |
|---|---|
| Systems of record | CRM, booking or scheduling, point of sale, ERP or accounting, billing, payroll, support tickets, call and text logs |
| Marketing and web | Web analytics, search console, ad accounts, review platforms, social accounts, email |
| Finance | P&L by unit, balance sheet, cash flow, budgets, unit economics, pricing history |
| Documents | Strategy papers, board decks, earlier analyses, research reports, contracts |
| People | Roles to interview, customers or lost prospects to call, front-line staff |
| Paid tools and accounts | Market data, SEO or ad data, industry databases the user subscribes to |
| Could be obtained | A data request to a team, a purchase, a survey to run, a partner's data, an export nobody has pulled yet |

Then ask the open question that finds the rest: **"What else could you get your hands on in the next week?"**

For each source record `status` (`have`, `can_get`, `cannot`, `unknown`), the `owner` (a role) and `how` it can be had. When the user can sign in to an account, offer to pull the export with them; they type their own passwords.

## 4. The client's colours (K-07)

When the deck is for a named client, ask: "Use the client's colours (Recommended) · Use one of our themes". Take the colours from the client's brand guide, logo or website stylesheet (the `theme-color` tag, CSS colour variables, the logo's fill), and record them in `meta.brand` with `source`. Use the primary colour for titles and dark fills and the accent for highlights; the renderer darkens either if it would not read on white. Never use a consulting firm's colours.

## 5. Read it back

Write `intake`, then read it back in one short message: the primary question, the secondary questions, the user's hypotheses and the alternatives you added, the data you will use first, and what you will ask for. Then continue with the workflow.

## Later in a deep deck: the project questionnaire (K-06)

After the workplan (`deep-deck.md`, Step 4b), turn every gap into a question the user can send:
- each inventory entry still `can_get` or `unknown`: who to ask and exactly what to ask for (fields, period, format);
- **how each key number is produced**: for the 5–8 metrics the answer rests on, how the business creates the record (what an "active customer", a "renewal" or a "return" means in their system), so no number is read wrongly;
- **which way cause runs**: for every driver the tree relies on, who controls what ("Does advertising drive sales, or do sales set the advertising budget?");
- interview questions for the roles in the inventory.

Record them in `questionnaire` (`to`, `question`, `purpose`, the `node_ids` and `inventory_ids` they serve), grouped by recipient, and give the user the list ready to send.
