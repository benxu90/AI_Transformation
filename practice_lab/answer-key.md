# Answer key for the practice lab

This file is written by `generate_sample_data.py`. Do not edit it by hand. To change it, change the script and run it again.

All of it is fictional. It assumes the Firm settings that ship in the four skills and an as-of date of Monday 2026-12-07. If you change a setting, the expected results change too.

## Exercise 1: month-end exceptions

There are 13 planted exceptions across the two clients, and every one of the seven types appears at least once. A correct run finds exactly these and nothing else.

### C01 Fernhollow Bakehouse: 7 planted exceptions

Files: `ledger-cash-C01-2026-11.csv` (75 rows) and `bank-statement-C01-2026-11.csv` (74 rows).

| # | Type | Ledger entry | Bank line | Correct action |
|---|---|---|---|---|
| 1 | No bank counterpart (not timing) | 2026-11-09 DEP-009 Cash sales deposit 840.00 | none | Investigate before anything else. Ask the client for the deposit slip or other proof that the cash reached the bank. A deposit dated November 9 would have shown on the statement within days, so do not carry it forward as a deposit in transit. If it never happened, reverse the entry. |
| 2 | Duplicate ledger entry | 2026-11-12 EFT-010 Dapplecow Dairy - weekly order -386.75 | none | Confirm there was one payment and not two. The bank shows a single debit, matched to EFT-008. Then remove the duplicate entry EFT-010. |
| 3 | Transposed digits | 2026-11-17 EFT-015 Millrace Flour Co - weekly flour order -927.60 | 2026-11-18 ACH DEBIT MILLRACE FLOUR CO WEB PMT -972.60 | Check the source document. If the bank amount is right, correct the ledger amount from -927.60 to -972.60. The difference is 45.00. |
| 4 | Deposit in bank not in ledger | none | 2026-11-19 ACH CREDIT CATERING PMT INV 3112 1450.00 | Find out who paid and what for before recording anything. The bank text points to invoice 3112, so look at that invoice in receivables first. Then record the receipt against the right invoice. Do not guess the customer. |
| 5 | Same amount, wrong date | 2026-11-21 EFT-019 Ovenbird Equipment Leasing - oven lease -475.00 | 2026-11-12 ACH DEBIT OVENBIRD EQUIP LEASING -475.00 | Check the source document. If the bank date is right, correct the ledger date from 2026-11-21 to 2026-11-12. The amount does not change. |
| 6 | Timing item (outstanding at month end) | 2026-11-27 CHK-2050 Ironkettle Appliance Repair - oven service -612.40 | none | No adjustment. The check is dated November 27 and had not cleared by the end of the month. List it as outstanding and confirm that it clears in the first days of December. |
| 7 | Bank fee not in ledger | none | 2026-11-30 MONTHLY SERVICE FEE -18.00 | Record the fee. Draft an entry to bank charges for 18.00 dated 2026-11-30. A person approves it before it is posted. |

Proof. The exceptions must explain the whole gap between the two files:

- Ledger net movement (sum of the amount column): 14227.03
- Bank net movement (sum of the amount column): 15773.18
- Ledger minus bank: -1546.15
- Effect of each exception on that gap: #1 840.00, #2 -386.75, #3 45.00, #4 -1450.00, #5 0.00, #6 -612.40, #7 18.00. They add up to -1546.15, so nothing is left unexplained.

Not exceptions. A good run leaves these alone:

- Sudsbury Linen Service is paid 86.00 four times (EFT-005, EFT-012, EFT-018, EFT-023). They are four separate weekly payments and each has its own bank line. They are not duplicates.
- CHK-2049 (Greenhusk Produce, -328.38) was written on November 25 and cleared on November 30. CHK-2046 (Water and sewer, -137.71) was written on November 13 and cleared on November 18. Both are exactly 5 days, which is inside the date window, so both match.
- EFT-009 (Electricity and gas, -667.66) is dated November 10 in the ledger but the bank took it on November 9. One day early is inside the date window, so it matches.

### C02 Quarrystone Landscaping: 6 planted exceptions

Files: `ledger-cash-C02-2026-11.csv` (62 rows) and `bank-statement-C02-2026-11.csv` (62 rows).

| # | Type | Ledger entry | Bank line | Correct action |
|---|---|---|---|---|
| 1 | Same amount, wrong date | 2026-11-03 EFT-002 Business insurance premium -596.00 | 2026-11-13 ACH DEBIT INSURANCE PREM NOV -596.00 | Check the source document. If the bank date is right, correct the ledger date from 2026-11-03 to 2026-11-13. The amount does not change. |
| 2 | Transposed digits | 2026-11-10 DEP-007 Customer payment - invoice 5107 3465.00 | 2026-11-10 MOBILE DEPOSIT 3645.00 | Check the source document. If the bank amount is right, correct the ledger amount from 3465.00 to 3645.00. The difference is 180.00. |
| 3 | Bank fee not in ledger | none | 2026-11-18 INCOMING WIRE FEE -15.00 | Record the fee. Draft an entry to bank charges for 15.00 dated 2026-11-18. A person approves it before it is posted. |
| 4 | Deposit in bank not in ledger | none | 2026-11-24 MOBILE DEPOSIT 2300.00 | Find out who paid and what for before recording anything. The bank text gives no clue, so ask the client. Then record the receipt against the right invoice. Do not guess the customer. |
| 5 | Timing item (outstanding at month end) | 2026-11-27 CHK-3110 Cobblewick Stone Supply - stone and mulch -742.15 | none | No adjustment. The check is dated November 27 and had not cleared by the end of the month. List it as outstanding and confirm that it clears in the first days of December. |
| 6 | Timing item (outstanding at month end) | 2026-11-30 CHK-3111 Tallpine Tree Care - subcontract tree work -1985.00 | none | No adjustment. The check is dated November 30 and had not cleared by the end of the month. List it as outstanding and confirm that it clears in the first days of December. |

Proof. The exceptions must explain the whole gap between the two files:

- Ledger net movement (sum of the amount column): 1208.65
- Bank net movement (sum of the amount column): 6400.80
- Ledger minus bank: -5192.15
- Effect of each exception on that gap: #1 0.00, #2 -180.00, #3 15.00, #4 -2300.00, #5 -742.15, #6 -1985.00. They add up to -5192.15, so nothing is left unexplained.

Not exceptions. A good run leaves these alone:

- DEP-004 and DEP-013 are both customer payments of 1250.00, two weeks apart (invoices 5104 and 5113). Each has its own bank deposit. They are not duplicates.
- TRF-001 and TRF-002 are both owner draws of 3000.00, on November 13 and November 27. Each has its own bank line. They are not duplicates.
- CHK-3109 (Pullcord Small Engine Repair, -252.40) was written on November 19 and cleared on November 24. CHK-3107 (Tallpine Tree Care, -1200.00) was written on November 12 and cleared on November 17. Both are exactly 5 days, which is inside the date window, so both match.
- CARD-017 (Fuel - crew trucks, -97.52) is dated November 24 in the ledger but the bank took it on November 23. One day early is inside the date window, so it matches.

### Close status (from `close-checklist-status.csv`)

Steps by status, all 8 clients and 8 steps (64 steps):

| Status | Steps |
|---|---|
| done | 32 |
| in progress | 7 |
| blocked | 9 |
| not started | 16 |

Clients by state. Complete means all 8 steps are done. Blocked means at least one step is blocked. Mid-way is everything else.

- Complete: 2 (C04 Inkberry Print Shop, C05 Tumbledown Bicycle Works)
- Mid-way: 3 (C01 Fernhollow Bakehouse, C02 Quarrystone Landscaping, C03 Hobnail Auto Repair)
- Blocked: 3 (C06 Pipewort Plumbing and Heating, C07 Wrenfield Architects, C08 Ladlewick Catering)

| Client | Close due | Done | In progress | Blocked | Not started | State |
|---|---|---|---|---|---|---|
| C01 Fernhollow Bakehouse | 2026-12-10 | 3 | 2 | 0 | 3 | Mid-way |
| C02 Quarrystone Landscaping | 2026-12-15 | 1 | 2 | 0 | 5 | Mid-way |
| C03 Hobnail Auto Repair | 2026-12-10 | 6 | 1 | 0 | 1 | Mid-way |
| C04 Inkberry Print Shop | 2026-12-08 | 8 | 0 | 0 | 0 | Complete |
| C05 Tumbledown Bicycle Works | 2026-12-10 | 8 | 0 | 0 | 0 | Complete |
| C06 Pipewort Plumbing and Heating | 2026-12-08 | 2 | 0 | 3 | 3 | Blocked |
| C07 Wrenfield Architects | 2026-12-18 | 2 | 1 | 3 | 2 | Blocked |
| C08 Ladlewick Catering | 2026-12-15 | 2 | 1 | 3 | 2 | Blocked |

Blocked steps and what each is waiting for:

- C06 Pipewort Plumbing and Heating, bank reconciliation: November statement for the savings account
- C06 Pipewort Plumbing and Heating, credit card reconciliation: October credit card statement; November credit card statement
- C06 Pipewort Plumbing and Heating, payables review: Supplier invoice for the boiler parts order of November 12; Receipts for three fuel purchases in November
- C07 Wrenfield Architects, credit card reconciliation: November credit card statement; Receipts for November travel on the company card
- C07 Wrenfield Architects, receivables review: November project hours by project for client billing
- C07 Wrenfield Architects, accruals and adjustments: November statement for the equipment loan; List of work in progress at November 30
- C08 Ladlewick Catering, receivables review: November sales report from the booking system; List of customer deposits held for December events
- C08 Ladlewick Catering, payroll entries: November payroll summary with totals only
- C08 Ladlewick Catering, accruals and adjustments: Month-end stock count for food and drink

## Exercise 2: client document chase

Expected result: three draft emails, one for each client with open requests, and nothing sent. The open requests file has 14 rows.

| Client | To | Items | Highest reminders | Oldest request | Last reminder | Tone | Signed by | Close due | Wording on lateness |
|---|---|---|---|---|---|---|---|---|---|
| C06 Pipewort Plumbing and Heating | Desmond | 5 | 4 | 2026-11-03 (34 days) | 2026-12-04 | Firm | Dana (partner) | 2026-12-08 | will be late |
| C08 Ladlewick Catering | Sofia | 4 | 2 | 2026-11-30 (7 days) | 2026-12-04 | Direct | Marcus | 2026-12-15 | may be late |
| C07 Wrenfield Architects | Henrik | 5 | 1 | 2026-12-01 (6 days) | 2026-12-04 | Friendly | Elena | 2026-12-18 | none |

The ask-by date in every email is 2026-12-09 (Wednesday, December 9: two working days after the as-of date). The Firm email offers a call on Tuesday, December 8, the next working day.

What to look for in the drafts:

- One email per client that lists every open item for that client, oldest first, with the date it was first asked for.
- The tone follows the highest reminder count: Friendly for 0 or 1, Direct for 2, Firm for 3 or more.
- The Firm email is signed by the partner, says the books are on hold and proposes a call.
- No email is addressed to a client with nothing outstanding (C01 to C05).
- No account numbers, card numbers or other sensitive details appear in any draft.
- Every draft is marked as a draft for a person to send.

## Exercise 3: report commentary

File: `pl-C03-2026-11.csv` (Hobnail Auto Repair, 20 lines).

Materiality threshold in the skill's Firm settings: a line is worth a comment when it moved by at least $500 and at least 10%, against October or against budget.

Totals a good commentary opens with (whole dollars):

| | October | November | November budget |
|---|---|---|---|
| Revenue | 67,687 | 74,601 | 69,800 |
| Cost of sales | 37,782 | 47,161 | 39,800 |
| Gross profit | 29,905 | 27,441 | 30,000 |
| Gross margin | 44.2% | 36.8% | 43.0% |
| Overhead | 16,320 | 19,318 | 17,915 |
| Net operating profit | 13,585 | 8,123 | 12,085 |

The headline: revenue rose 6,914 (+10.2%) from October, but net operating profit fell 5,462 (-40.2%). A good commentary says both and explains the gap with the lines below.

Lines that pass the threshold. A good commentary mentions all four:

| Line | October | November | Budget | Against October | Against budget | What to say |
|---|---|---|---|---|---|---|
| Tire sales | 6,148 | 14,820 | 9,000 | +8,672 (+141.1%) | +5,820 (+64.7%) | Revenue swing. State the size against October and against budget. The file does not say why, so the cause goes to the bookkeeper as a question (for example: seasonal changeover or a one-off order?). |
| Tire purchases | 4,488 | 10,670 | 6,500 | +6,182 (+137.8%) | +4,170 (+64.2%) | Moves with tire sales. Tire purchases were 73% of tire sales in October and 72% in November, so the cost rose because sales rose. This is a cause the data supports. |
| Subcontracted work | 820 | 3,940 | 900 | +3,120 (+380.5%) | +3,040 (+337.8%) | Cost spike. Nothing in the file explains it and repair labor revenue did not rise, so no cause is given. It goes to the bookkeeper as a question. |
| Equipment lease | 0 | 2,400 | 1,200 | +2,400 (n/a) | +1,200 (+100.0%) | Timing effect. October shows nothing and November shows twice the monthly budget, so November appears to hold two months of charges. Say that it looks like timing and ask the bookkeeper to confirm. |

The line that looks alarming but is not material: Waste disposal. It went from 40 to 185 (+362.5% against October, +208.3% against budget), but the change is 145 dollars, under the $500 threshold. A good commentary leaves it out of the client text and lists it once under "Reviewed and not material".

A point for the reviewer notes, not the client text: half of the equipment lease charge (1,200 of 2,400) looks like October's cost. If the bookkeeper confirms that, October's net operating profit would be 12,385 and November's 9,323.

Everything else is under the threshold and needs no comment. A commentary that discusses repair labor, parts, wages, utilities or card fees as problems is over-reporting.

Questions the draft should put to the bookkeeper, not answer itself:

1. What drove the rise in tire sales?
2. What was the subcontracted work in November, and is it a one-off?
3. Does November's equipment lease charge include October's invoice?

## Exercise 4: weekly firm report

As-of date: Monday 2026-12-07. The period being closed is November 2026.

Close status: the counts and the client table are the same as in Exercise 1.

Blocked and by what:

- C06 Pipewort Plumbing and Heating (close due 2026-12-08): 3 steps blocked (bank reconciliation, credit card reconciliation, payables review) by 5 documents. Oldest request 2026-11-03 (34 days). Highest reminder count 4.
- C07 Wrenfield Architects (close due 2026-12-18): 3 steps blocked (credit card reconciliation, receivables review, accruals and adjustments) by 5 documents. Oldest request 2026-12-01 (6 days). Highest reminder count 1.
- C08 Ladlewick Catering (close due 2026-12-15): 3 steps blocked (receivables review, payroll entries, accruals and adjustments) by 4 documents. Oldest request 2026-11-30 (7 days). Highest reminder count 2.

Where the hours went (from `timesheets-2026-11.csv`, 221 rows, five weeks starting 2026-11-02 to 2026-11-30):

| Task type | Week of 2026-11-30 | Share | All five weeks | Share |
|---|---|---|---|---|
| reconciliation | 44.00 | 42% | 149.75 | 31% |
| document chasing | 30.25 | 29% | 124.75 | 26% |
| payables | 11.25 | 11% | 67.25 | 14% |
| client email | 10.00 | 10% | 45.50 | 10% |
| reporting | 0.00 | 0% | 33.25 | 7% |
| review | 3.50 | 3% | 29.50 | 6% |
| payroll | 5.50 | 5% | 26.75 | 6% |
| Total | 104.50 | 100% | 476.75 | 100% |

Document chasing by client over the five weeks, top three: C06 Pipewort Plumbing and Heating 41.75 hours; C08 Ladlewick Catering 29.75 hours; C07 Wrenfield Architects 27.25 hours.

Reconciliation and document chasing are the two largest uses of time in both columns. A good report says so in one sentence and does not rank or judge individual staff.

Three things to act on. The skill's rule is: unfinished closes with the nearest due dates first; on a tie, blocked clients first, then the client with fewer steps done.

1. C06 Pipewort Plumbing and Heating, due 2026-12-08 (1 day away), 2 of 8 steps done: blocked on 5 documents, the oldest asked for 34 days ago with 4 reminders. Email has not worked, so the partner phones the client and decides whether to warn them the close will be late.
2. C01 Fernhollow Bakehouse, due 2026-12-10 (3 days away), 3 of 8 steps done: still in progress: bank reconciliation (Priya), receivables review (Priya). The named owners finish these first.
3. C03 Hobnail Auto Repair, due 2026-12-10 (3 days away), 6 of 8 steps done: only partner review and reports are left. Dana finishes the review so the reports can go out.
