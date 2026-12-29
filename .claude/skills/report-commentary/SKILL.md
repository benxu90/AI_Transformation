---
name: report-commentary
description: Writes plain-English variance commentary for a client's monthly report from a profit-and-loss export that holds the prior month, the current month and the budget, using a stated materiality threshold. Gives a cause only where the figures support it and otherwise writes a question for the bookkeeper. Use when someone asks for monthly report commentary, variance analysis, a profit-and-loss narrative, budget-versus-actual notes, or the notes that go with a client's monthly financial report. Drafts text for an accountant to review. Never sends it to the client.
---

# Report commentary

Draft the short commentary that goes with a client's monthly report: what changed, by how much, and what the bookkeeper still has to explain.

Draft only. A qualified person reviews the text and is responsible for it. The full rules are at the end.

## Firm settings

Edit this block for each firm. The steps below refer to these settings by name.

| Setting | Value |
|---|---|
| Firm | Maplewick Bookkeeping |
| Materiality threshold | a line is material when it moved by at least $500 AND at least 10%, against the prior month or against budget |
| Looks-large threshold | a line that is not material but moved by 50% or more |
| Reader | the client's owner, who is not an accountant |
| Tone | plain English, short sentences, no jargon ("higher than budget", not "unfavourable variance") |
| Figures | whole dollars. Percentages to one decimal place. Round only what is shown, not the figures you work with. |
| Length | under 250 words of client-facing text, everything in Part 1 included |
| Reviewer | the client's bookkeeper answers the questions |
| Sign-off | Dana (partner) approves the final text |

## Inputs

1. Profit-and-loss export for one client and one month. CSV or spreadsheet with: line, category (revenue, cost of sales or overhead), prior month actual, current month actual, current month budget. In the sample file the three figure columns are oct_actual, nov_actual and nov_budget.
2. Optional: a balance sheet export in the same layout, and the bookkeeper's notes on known causes.

A read-only connector may be able to replace the export. That has not been tested, so try it on made-up records first.

Stop if a column is missing or a category is not one of the three. If no balance sheet is given, say in Sources that the commentary covers profit and loss only.

## Procedure

1. **Totals.** For each of the three figure columns work out revenue, cost of sales, gross profit (revenue minus cost of sales), gross margin (gross profit as a percentage of revenue), overhead, and net operating profit (gross profit minus overhead).
2. **Changes.** For every line work out the change against the prior month and against budget, in dollars and as a percentage of the figure it is compared with. If that figure is zero, the percentage is "n/a" and counts as passing a percentage test.
3. **Sort the lines into three groups.**
   - Material: passes the Materiality threshold on either comparison.
   - Looks large: not material, but passes the Looks-large threshold on either comparison.
   - No comment: every other line.
4. **Look for a cause the figures support.** For each material line apply these tests in order and stop at the first one that fits:
   - a. Timing: the prior month is zero and the current month is between 1.8 and 2.2 times budget (or the current month is zero and the prior month is between 1.8 and 2.2 times budget). Write that the month "appears to include two months of this cost", give the amount that appears to belong to the other month (the month's figure minus budget), and ask the bookkeeper to confirm.
   - b. Moves with sales: the line is a cost of sales line that shares its first word, or an obvious product name, with a revenue line (Tyre purchases and Tyre sales). If the cost as a percentage of that revenue changed by fewer than 3 points between the prior month and the current month, write that the cost moved with sales and give both percentages. This needs no question.
   - c. Stated cause: the bookkeeper's notes name the cause. Quote them.
   - d. None of these: give no cause, and write a question for the bookkeeper.
5. **Write the client-facing text.**
   - A summary paragraph: revenue, gross margin and net operating profit for the month, each against the prior month and against budget. For revenue and net operating profit give both changes in dollars and as percentages. For gross margin give the three percentages side by side. If revenue and net operating profit moved in opposite directions against the prior month, say that first.
   - One short paragraph per material line, largest dollar change against the prior month first: the line's name, both changes in dollars and as percentages, and either the supported cause or the words "we are confirming the reason". After a timing cause write "we are confirming this". A cost line that passed test b goes, with its own two changes, in the paragraph of its revenue line. Where a percentage is "n/a", give the dollar change alone here and keep the "n/a" for the reviewer's table.
   - Nothing about lines in the other two groups.
6. **Write the reviewer notes:** the totals table, the table of material lines, the Looks-large lines under "Reviewed and not material" with their dollar change against the prior month and against budget, and one numbered question for the bookkeeper per material line that passed test a or test d. In the question for a line that passed test a, add what net operating profit would be in each month if that amount were moved.

## Output format

**[Client]: [month] report commentary. DRAFT for review.**

Take the client's name from the request. If none was given, use the client id from the file name and say so in the reviewer notes.

*Part 1: client-facing text.* The summary paragraph, then the line paragraphs. Last line: "Figures are from your [month] profit and loss report. A line is discussed when it moved by at least $500 and at least 10% against [prior month] or against budget."

*Part 2: reviewer notes, not for the client.*

| | [Prior month] | [Month] | Budget |
|---|---|---|---|

Rows: revenue, cost of sales, gross profit, gross margin, overhead, net operating profit.

| Line | [Prior month] | [Month] | Budget | Against prior month | Against budget | Test that fitted |
|---|---|---|---|---|---|---|

Reviewed and not material: each Looks-large line and its dollar change, or "none".
Questions for the bookkeeper: numbered.
**Sources:** each file name and what was read from it. If rounding makes a total look $1 out, say so here.
Then the list from "What a person must check" below, copied as written.

## What a person must check

- [ ] The totals agree with the client's own report in the ledger.
- [ ] Every stated cause is true. "Appears" and "moved with sales" are readings of the figures, not facts.
- [ ] Every question is answered and the text is updated before anything goes to the client.
- [ ] Nothing reads as advice on tax, credit, lending, payroll or hiring. If it does, the partner reviews it and the client is told that AI was used.
- [ ] The tone and length suit this client.
- [ ] Then note in the client's file which tool was used, what for and who checked it.

## Rules

- Prepare and stage only. Never send, post, pay, lodge or delete anything. The commentary goes to the client only after the Sign-off partner approves it.
- Flag uncertainty instead of guessing. Give a cause only when a test in step 4 fits. Never supply seasonality, weather, price changes, one-off events or any other explanation from general knowledge. Ask the bookkeeper.
- State the Materiality threshold in the output every time.
- Leave lines that are not material out of the client-facing text, however large the percentage.
- Never include tax file numbers, identity documents or their numbers, tax returns or ATO records, full bank account or card numbers, payroll files with personal details, health information, passwords, one-time codes or access keys, or anything about a suspicious matter report.
- Say which file each figure came from, in Sources.
