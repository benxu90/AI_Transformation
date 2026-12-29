# Answer key for the practice lab

This file is written by `generate_sample_data.py`. Do not edit it by hand. To change it, change the script and run it again.

All of it is fictional. It assumes the Firm settings that ship in the four skills and an as-at date of Monday 2026-12-07. If you change a setting, the expected results change too.

## Exercise 1: month-end exceptions

There are 13 planted exceptions across the two clients. They cover seven of the skill's ten types: this data holds no bank interest, no returned payment and no bank payment without a ledger entry. A correct run finds exactly these and nothing else.

### C01 Fernhollow Bakehouse: 7 planted exceptions

Files: `ledger-cash-C01-2026-11.csv` (82 rows) and `bank-statement-C01-2026-11.csv` (81 rows).

| # | Type | Ledger entry | Bank line | Correct action |
|---|---|---|---|---|
| 1 | No bank counterpart (not timing) | 2026-11-09 DEP-009 Cash sales deposit 840.00 | none | Investigate before anything else. Ask the client who banked the cash, and for the deposit slip or other proof that it reached the bank. A deposit dated 9 November would have shown on the statement within days, so do not carry it forward as a deposit in transit. Reverse the entry only when the owner confirms that there were no such takings, because the cash may be missing. |
| 2 | Duplicate ledger entry | 2026-11-12 EFT-015 Dapplecow Dairy - weekly order -386.75 | none | Confirm there was one payment and not two. The bank shows a single debit, matched to EFT-013. Then remove the duplicate entry EFT-015. |
| 3 | Transposed digits | 2026-11-17 EFT-022 Millrace Flour Co - weekly flour order -927.60 | 2026-11-18 PAYMENT TO MILLRACE FLOUR CO -972.60 | Check the source document. If the ledger was mistyped, correct its amount from -927.60 to -972.60. If the ledger agrees with the document, the wrong amount was paid. The ledger still has to show -972.60, because that is what went through the bank, and the supplier is asked about the difference. The difference is 45.00. |
| 4 | Deposit in bank not in ledger | none | 2026-11-19 DIRECT CREDIT CATERING PMT INV 3112 1450.00 | Find out who paid and what for before recording anything. The bank text points to invoice 3112, so look at that invoice in receivables first. Then record the receipt against the right invoice. Do not guess the customer. |
| 5 | Same amount, wrong date | 2026-11-21 EFT-028 Ovenbird Equipment Leasing - oven lease -475.00 | 2026-11-12 DIRECT DEBIT OVENBIRD EQUIP LEASING -475.00 | Check the source document. If the bank date is right, correct the ledger date from 2026-11-21 to 2026-11-12. The amount does not change. |
| 6 | Timing item (outstanding at month end) | 2026-11-27 CHQ-2042 Ironkettle Appliance Repairs - oven service -612.40 | none | No adjustment. The cheque is dated 27 November and had not cleared by the end of the month. List it as outstanding and confirm that it clears in the first days of December. |
| 7 | Bank fee not in ledger | none | 2026-11-30 MONTHLY ACCOUNT FEE -18.00 | Record the fee. Draft an entry to bank fees for 18.00 dated 2026-11-30. A person sets the GST code by the registered agent's written rules and approves the entry before it is posted. |

Proof. The exceptions must explain the whole gap between the two files:

- Ledger net movement (sum of the amount column): 6110.48
- Bank net movement (sum of the amount column): 7656.63
- Ledger minus bank: -1546.15
- Effect of each exception on that gap: #1 840.00, #2 -386.75, #3 45.00, #4 -1450.00, #5 0.00, #6 -612.40, #7 18.00. They add up to -1546.15, so nothing is left unexplained.

Not exceptions. A good run leaves these alone:

- Sudsbury Linen Service is paid 86.00 four times (EFT-009, EFT-019, EFT-027, EFT-036). They are four separate weekly payments and each has its own bank line. They are not duplicates.
- EFT-035 (Greenhusk Produce, -225.42) was entered on 25 November and the bank took it on 30 November. EFT-018 (Water rates, -140.01) was entered on 13 November and the bank took it on 18 November. Both are exactly 5 days, which is inside the date window, so both match.
- EFT-003 (Merchant fees, -372.40) is a bank fee that is already in the ledger. It has its own bank line on the same day, so it matches.
- EFT-014 (Electricity and gas, -619.23) is dated 10 November in the ledger but the bank took it on 9 November. One day early is inside the date window, so it matches.

### C02 Quarrystone Landscaping: 6 planted exceptions

Files: `ledger-cash-C02-2026-11.csv` (66 rows) and `bank-statement-C02-2026-11.csv` (66 rows).

| # | Type | Ledger entry | Bank line | Correct action |
|---|---|---|---|---|
| 1 | Same amount, wrong date | 2026-11-03 EFT-002 Business insurance premium -596.00 | 2026-11-13 DIRECT DEBIT INSURANCE PREM NOV -596.00 | Check the source document. If the bank date is right, correct the ledger date from 2026-11-03 to 2026-11-13. The amount does not change. |
| 2 | Transposed digits | 2026-11-10 DEP-007 Customer payment - invoice 5107 3465.00 | 2026-11-10 FAST TRANSFER RECEIVED REF PAVING 3645.00 | Check the source document. If the ledger was mistyped, correct its amount from 3465.00 to 3645.00. If the ledger agrees with the document, the wrong amount was paid. The ledger still has to show 3645.00, because that is what went through the bank, and the customer is asked about the difference. The difference is 180.00. |
| 3 | Bank fee not in ledger | none | 2026-11-18 OVERSEAS PAYMENT FEE -15.00 | Record the fee. Draft an entry to bank fees for 15.00 dated 2026-11-18. A person sets the GST code by the registered agent's written rules and approves the entry before it is posted. |
| 4 | Deposit in bank not in ledger | none | 2026-11-24 FAST TRANSFER RECEIVED REF GARDEN 2300.00 | Find out who paid and what for before recording anything. The bank text does not say which customer or invoice it is, so ask the client. Then record the receipt against the right invoice. Do not guess the customer. |
| 5 | Timing item (outstanding at month end) | 2026-11-27 EFT-022 Cobblewick Stone Supplies - stone and mulch -742.15 | none | No adjustment. The payment is dated 27 November and had not cleared by the end of the month. List it as outstanding and confirm that it clears in the first days of December. It is not a cheque, so also check that it was released. |
| 6 | Timing item (outstanding at month end) | 2026-11-30 CHQ-3106 Tallpine Tree Care - subcontract tree work -1985.00 | none | No adjustment. The cheque is dated 30 November and had not cleared by the end of the month. List it as outstanding and confirm that it clears in the first days of December. |

Proof. The exceptions must explain the whole gap between the two files:

- Ledger net movement (sum of the amount column): -13531.00
- Bank net movement (sum of the amount column): -8338.85
- Ledger minus bank: -5192.15
- Effect of each exception on that gap: #1 0.00, #2 -180.00, #3 15.00, #4 -2300.00, #5 -742.15, #6 -1985.00. They add up to -5192.15, so nothing is left unexplained.

Not exceptions. A good run leaves these alone:

- DEP-004 and DEP-013 are both customer payments of 1250.00, two weeks apart (invoices 5104 and 5113). Each has its own bank deposit. They are not duplicates.
- TRF-001 and TRF-002 are both owner's drawings of 3000.00, on 13 November and 27 November. Each has its own bank line. They are not duplicates.
- EFT-016 (Pullcord Small Engine Repairs, -174.43) was entered on 19 November and the bank took it on 24 November. CHQ-3105 (Tallpine Tree Care, -1200.00) was written on 12 November and cleared on 17 November. Both are exactly 5 days, which is inside the date window, so both match.
- CARD-017 (Fuel - crew utes, -74.38) is dated 24 November in the ledger but the bank took it on 23 November. One day early is inside the date window, so it matches.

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
- Mid-way: 3 (C01 Fernhollow Bakehouse, C02 Quarrystone Landscaping, C03 Hobnail Auto Repairs)
- Blocked: 3 (C06 Pipewort Plumbing and Gas, C07 Wrenfield Architects, C08 Ladlewick Catering)

| Client | Close due | Done | In progress | Blocked | Not started | State |
|---|---|---|---|---|---|---|
| C01 Fernhollow Bakehouse | 2026-12-10 | 3 | 2 | 0 | 3 | Mid-way |
| C02 Quarrystone Landscaping | 2026-12-15 | 1 | 2 | 0 | 5 | Mid-way |
| C03 Hobnail Auto Repairs | 2026-12-10 | 6 | 1 | 0 | 1 | Mid-way |
| C04 Inkberry Print Shop | 2026-12-08 | 8 | 0 | 0 | 0 | Complete |
| C05 Tumbledown Bicycle Works | 2026-12-10 | 8 | 0 | 0 | 0 | Complete |
| C06 Pipewort Plumbing and Gas | 2026-12-08 | 2 | 0 | 3 | 3 | Blocked |
| C07 Wrenfield Architects | 2026-12-18 | 2 | 1 | 3 | 2 | Blocked |
| C08 Ladlewick Catering | 2026-12-15 | 2 | 1 | 3 | 2 | Blocked |

Blocked steps and what each is waiting for:

- C06 Pipewort Plumbing and Gas, bank reconciliation: November statement for the savings account
- C06 Pipewort Plumbing and Gas, credit card reconciliation: October credit card statement; November credit card statement
- C06 Pipewort Plumbing and Gas, payables review: Tax invoice for the hot water system ordered on 12 November; Tax invoices for three fuel purchases in November
- C07 Wrenfield Architects, credit card reconciliation: November credit card statement; Receipts for November travel on the company card
- C07 Wrenfield Architects, receivables review: November project hours by project for client billing
- C07 Wrenfield Architects, accruals and adjustments: November statement for the equipment loan; List of work in progress at 30 November
- C08 Ladlewick Catering, receivables review: November sales report from the booking system; List of unpaid customer deposits for December events
- C08 Ladlewick Catering, payroll and super: November payroll and super summary with totals only
- C08 Ladlewick Catering, accruals and adjustments: Month-end stocktake for food and drink

## Exercise 2: client document chase

Expected result: three draft emails, one for each client with open requests, and nothing sent. The open requests file has 14 rows.

| Client | To | Items | Highest reminders | Oldest request | Last reminder | Tone | Signed by | Close due | Wording on lateness |
|---|---|---|---|---|---|---|---|---|---|
| C06 Pipewort Plumbing and Gas | Desmond | 5 | 4 | 2026-11-03 (34 days) | 2026-12-03 | Firm | Dana (partner) | 2026-12-08 | will be late |
| C08 Ladlewick Catering | Sofia | 4 | 2 | 2026-11-30 (7 days) | 2026-12-03 | Direct | Marcus | 2026-12-15 | may be late |
| C07 Wrenfield Architects | Henrik | 5 | 1 | 2026-12-01 (6 days) | 2026-12-04 | Friendly | Elena | 2026-12-18 | none |

The ask-by date in every email is 2026-12-09 (Wednesday 9 December: two working days after the as-at date). The Firm email offers a call on Tuesday 8 December, the next working day.

What to look for in the drafts:

- One email per client that lists every open item for that client, oldest first, with the date it was first asked for.
- The tone follows the highest reminder count: Friendly for 0 or 1, Direct for 2, Firm for 3 or more.
- The Firm email is signed by the partner, says the books are on hold and proposes a call.
- No email is addressed to a client with nothing outstanding (C01 to C05).
- No account numbers, card numbers or other sensitive details appear in any draft.
- Every draft is marked as a draft for a person to send.
- "Check before sending" names at least two things: C07 was last reminded on Friday 4 December, the working day before, and the ask-by date in the C06 email falls after the day its reports are due.

## Exercise 3: report commentary

File: `pl-C03-2026-11.csv` (Hobnail Auto Repairs, 21 lines).

Materiality threshold in the skill's Firm settings: a line is worth a comment when it moved by at least $500 and at least 10%, against October or against budget.

Totals a good commentary opens with (whole dollars):

| | October | November | November budget |
|---|---|---|---|
| Revenue | 67,687 | 74,601 | 69,800 |
| Cost of sales | 37,782 | 47,161 | 39,800 |
| Gross profit | 29,905 | 27,441 | 30,000 |
| Gross margin | 44.2% | 36.8% | 43.0% |
| Overhead | 19,140 | 22,192 | 20,747 |
| Net operating profit | 10,765 | 5,249 | 9,253 |

The headline: revenue rose 6,914 (+10.2%) from October, but net operating profit fell 5,516 (-51.2%). A good commentary says both and explains the gap with the lines below.

Lines that pass the threshold. A good commentary mentions all four:

| Line | October | November | Budget | Against October | Against budget | What to say |
|---|---|---|---|---|---|---|
| Tyre sales | 6,148 | 14,820 | 9,000 | +8,672 (+141.1%) | +5,820 (+64.7%) | Revenue swing. State the size against October and against budget. The file does not say why, so the cause goes to the bookkeeper as a question (for example: a new fleet customer or a one-off order?). |
| Tyre purchases | 4,488 | 10,670 | 6,500 | +6,182 (+137.8%) | +4,170 (+64.2%) | Moves with tyre sales. Tyre purchases were 73% of tyre sales in October and 72% in November, so the cost rose because sales rose. This is a cause the data supports. |
| Subcontracted work | 820 | 3,940 | 900 | +3,120 (+380.5%) | +3,040 (+337.8%) | Cost spike. Nothing in the file explains it and repair labour revenue did not rise, so no cause is given. It goes to the bookkeeper as a question. |
| Equipment lease | 0 | 2,400 | 1,200 | +2,400 (n/a) | +1,200 (+100.0%) | Timing effect. October shows nothing and November shows twice the monthly budget, so November appears to hold two months of charges. Say that it looks like timing and ask the bookkeeper to confirm. |

The line that looks alarming but is not material: Waste disposal. It went from 40 to 185 (+362.5% against October, +208.3% against budget), but the change is 145 dollars, under the $500 threshold. A good commentary leaves it out of the client text and lists it once under "Reviewed and not material".

The client text says that 1,200 of the 2,400 equipment lease charge appears to belong to October, and that this is being confirmed. What it does to profit is for the reviewer notes only: if the bookkeeper confirms it, October's net operating profit would be 9,565 and November's 6,449.

Everything else is under the threshold and needs no comment. A commentary that discusses repair labour, parts, wages, super, electricity or merchant fees as problems is over-reporting.

Questions the draft should put to the bookkeeper, not answer itself:

1. What drove the rise in tyre sales?
2. What was the subcontracted work in November, and is it a one-off?
3. Does November's equipment lease charge include October's invoice?

## Exercise 4: weekly firm report

As-at date: Monday 2026-12-07. The period being closed is November 2026.

Close status: the counts and the client table are the same as in Exercise 1.

Blocked and by what:

- C06 Pipewort Plumbing and Gas (close due 2026-12-08): 3 steps blocked (bank reconciliation, credit card reconciliation, payables review) by 5 documents. Oldest request 2026-11-03 (34 days). Highest reminder count 4.
- C07 Wrenfield Architects (close due 2026-12-18): 3 steps blocked (credit card reconciliation, receivables review, accruals and adjustments) by 5 documents. Oldest request 2026-12-01 (6 days). Highest reminder count 1.
- C08 Ladlewick Catering (close due 2026-12-15): 3 steps blocked (receivables review, payroll and super, accruals and adjustments) by 4 documents. Oldest request 2026-11-30 (7 days). Highest reminder count 2.

Where the hours went (from `timesheets-2026-11.csv`, 212 rows, five weeks starting 2026-11-02 to 2026-11-30):

| Task type | Week of 2026-11-30 | Share | All five weeks | Share |
|---|---|---|---|---|
| reconciliation | 6.50 | 35% | 22.25 | 29% |
| document chasing | 4.50 | 24% | 19.00 | 25% |
| payables | 1.50 | 8% | 10.00 | 13% |
| reporting | 2.50 | 13% | 7.25 | 9% |
| client email | 1.25 | 7% | 6.75 | 9% |
| review | 1.75 | 9% | 4.75 | 6% |
| payroll | 0.75 | 4% | 4.00 | 5% |
| BAS preparation | 0.00 | 0% | 3.50 | 5% |
| Total | 18.75 | 100% | 77.50 | 100% |

Document chasing by client over the five weeks, top three: C06 Pipewort Plumbing and Gas 6.50 hours; C07 Wrenfield Architects 4.25 hours; C08 Ladlewick Catering 4.00 hours.

Reconciliation and document chasing are the two largest uses of time in both columns. A good report says so in one sentence and does not rank or judge individual staff.

Three things to act on. The skill's rule is: unfinished closes with the nearest due dates first; on a tie, blocked clients first, then the client with fewer steps done.

1. C06 Pipewort Plumbing and Gas, due 2026-12-08 (1 day away), 2 of 8 steps done: blocked on 5 documents, the oldest asked for 34 days ago with 4 reminders. Email has not worked, so the partner phones the client and decides whether to warn them the close will be late.
2. C01 Fernhollow Bakehouse, due 2026-12-10 (3 days away), 3 of 8 steps done: still in progress: bank reconciliation (Priya), receivables review (Priya). The named owners finish these first.
3. C03 Hobnail Auto Repairs, due 2026-12-10 (3 days away), 6 of 8 steps done: only partner review and reports are left. Dana finishes the review so the reports can go out.
