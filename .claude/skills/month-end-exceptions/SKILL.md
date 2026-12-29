---
name: month-end-exceptions
description: Reconciles a client's cash ledger export against its bank statement export for one month and lists every exception with a proposed action and a confidence note, then summarises where each client's month-end close stands from the close checklist. Use when someone asks for a bank reconciliation, month-end exceptions, unmatched or missing transactions, a reconciliation discrepancy, outstanding or unpresented cheques, or a close-status summary at a bookkeeping or accounting firm. Prepares work for a bookkeeper to review. Never posts, adjusts or deletes anything.
---

# Month-end exceptions

Find every difference between a client's cash ledger and its bank statement for one month, propose an action for each, and show where each client's close stands, so that a bookkeeper reviews exceptions instead of ticking off matches.

Prepare and stage only. A person approves every adjustment. The full rules are at the end.

## Firm settings

Edit this block for each firm. The steps below refer to these settings by name.

| Setting | Value |
|---|---|
| Firm | Maplewick Bookkeeping |
| Date window | 5 calendar days |
| Fee words | ACCOUNT FEE, ACCOUNT KEEPING FEE, ACCOUNT SERVICE FEE, ACCOUNT SERVICING FEE, PLAN FEE, TRANSACTION FEE, OVERSEAS PAYMENT FEE, MERCHANT FEE, DISHONOUR FEE, SERVICE CHARGE. These are words a bank prints on its own charges, so add your bank's. A plural counts too. Whole words only: FRANCHISE FEES and COFFEE do not count. |
| Interest words | INTEREST CHARGED, DEBIT INTEREST, CREDIT INTEREST, INTEREST PAID |
| Return words | RETURNED, DISHONOUR, DISHONOURED, REJECTED, REVERSAL |
| Cheque words | CHQ, CHEQUE. If the ledger marks a cheque another way, for example with a number alone, say so here. |
| Amount match | exact, to the cent |
| Reviewer | the bookkeeper who owns the client's bank reconciliation step |
| Sign-off | Dana (partner) |
| As-at date | today, unless the user gives one |

## Inputs

1. Cash ledger export for one client, one bank account and one month. CSV or spreadsheet with: date, ref, description, amount (deposits positive, payments negative).
2. Bank statement export for the same account and month: date, description, amount (same signs).
3. Optional: close checklist (client_id, step, status, owner_first_name, date_done, blocked_reason) and client list (client_id, client_name, close_due_day).
4. Optional: last month's list of outstanding items.

A read-only connector may be able to replace the ledger export. That has not been tested, so try it on made-up records first.

Stop and say what is wrong if a column is missing, the signs look reversed, or anything in the files shows that they cover different months or accounts. If neither file names the account, carry on and say so in Sources. For more than one client, run steps 1 to 7 once per client.

## Procedure

Compare amounts to the cent. Every row must end up matched, set aside in step 2 or 5, or in exactly one exception, and a row is never used twice.

- **Last days of the month:** the Date window, counted back from month end. For November and 5 days: the 26th to the 30th.
- **First days of the month:** the Date window, counted forward from the 1st. For 5 days: the 1st to the 5th.
- **Cheque numbers:** in every step, never pair two rows that show different cheque numbers. Ignore zeros at the front: 002041 and 2041 are the same.

1. **Load and total.** For each file note the row count, the first and last date, and the net movement (the sum of the amount column).
2. **Prior-month items.** If last month's outstanding list was given, pair each item with the earliest unused bank row of the same amount and set both aside: the item has cleared. An item with no such bank row is still outstanding. If no list was given, say so in the output.
3. **Pass 1, exact.** Take the ledger rows in file order. Match each to the first unused bank row with the same amount and the same date.
4. **Pass 2, date window.** Take the remaining ledger rows in file order. Match each to an unused bank row with the same amount and a date within the Date window, before or after. A gap of exactly the Date window is inside it: with 5 days, the 13th and the 18th match. If several qualify, take the closest date, then the earliest. Then take each ledger row still unmatched that is a cheque the client wrote (its ref or description has one of the Cheque words and its amount is negative). Match it to an unused bank row for a cheque with the same amount, dated on or after it, however long the gap: a cheque can take weeks to be banked.
5. **Pass 3, likely errors.** Test the rows still unmatched in this order. In b and c, if several bank rows qualify, take the closest date, then the earliest.
   - a. Entry and its reversal: two unmatched ledger rows with opposite amounts, where one says that it reverses or corrects an entry. They cancel. Set both aside and name them under the table.
   - b. Same amount, wrong date: an unmatched ledger row and an unmatched bank row with the same amount, dated further apart than the Date window. Leave two cases for step 6, because they are more likely two different payments: a ledger row in the last days of the month with a bank row in the first days, or the reverse, and a ledger row whose payee and amount appear in the ledger more than once that month.
   - c. Transposed digits: an unmatched ledger row and an unmatched bank row with the same sign, dated within the Date window, whose amounts are the same digits with two adjacent digits swapped (927.60 and 972.60). The difference is always divisible by 9.
   - d. Duplicate ledger entry: an unmatched ledger row with the same amount and the same payee as another ledger row dated within the Date window, unless the two show different invoice or cheque numbers. If both are unmatched, flag the later one. Show the flagged row as the ledger entry and "none" as the bank line.
6. **Classify what is left.** Each remaining row is an exception on its own. The first line that fits settles its type:
   - Bank row whose description contains one of the Fee words: Bank fee not in ledger.
   - Bank row whose description contains one of the Interest words: Bank interest not in ledger.
   - Bank row whose description contains one of the Return words: Returned payment not in ledger.
   - Any other bank row with a positive amount: Deposit in bank not in ledger.
   - Any other bank row with a negative amount: Bank payment not in ledger.
   - Ledger row for a cheque the client wrote, whatever its date: Timing item (outstanding at month end). If it is dated before the last days of the month, add the note "older cheque". A cheque the client received and entered as a deposit is not covered here: use the next two lines.
   - Any other ledger row dated in the last days of the month: Timing item (outstanding at month end).
   - Any other ledger row: No bank counterpart (not timing).

   Then add these notes where they apply:
   - "Possible prior-month item": a "No bank counterpart (not timing)" row dated in the first days of the month. If no outstanding list was given, also any bank row with no ledger entry that is dated in the first days, and any "Bank payment not in ledger" that is a cheque, whatever its date.
   - "May be one transaction": a ledger row with no bank line (not a duplicate) and a bank row with no ledger entry, both money in or both money out. They show the same cheque number, or they are dated within the Date window of each other and share a payee, a purpose or an invoice number, or are both cash deposits. One side may have a wrong amount. They stay two exceptions, and each names the other. A row that has both notes keeps only this one.
7. **Proof.** Ledger net movement minus bank net movement must equal the sum of the exception effects. The effect of an exception is its ledger amount minus its bank amount, with a missing side counted as zero. A bank row set aside in step 2 counts here in the same way, with zero for its ledger side. If the two figures differ, recheck from step 3. Never present a result that fails the proof without saying so and giving the unexplained amount.
8. **Close status.** If no checklist was given, leave this part out and say so in Sources. If one was given: count steps by status across all clients. Give each client a state: Complete (all steps done), Blocked (at least one step blocked) or Mid-way (anything else). Each close due date is close_due_day in the month after the month being closed.

## Output format

**Reconciliation: [client], [month]**

Start with three points: rows, date range and net movement for each file; how many pairs matched in pass 1, how many in pass 2, and how many exceptions there are (count the rows of the table below); whether last month's outstanding list was given and, if so, how many of its items cleared. If a close checklist was given, add a fourth point naming the Reviewer.

| # | Type | Ledger entry | Bank line | Proposed action (needs approval) | Confidence |
|---|---|---|---|---|---|

Sort by the ledger date, or by the bank date where there is no ledger entry. Write a ledger entry as date, ref, description, amount and a bank line as date, description, amount. A missing side is "none". Use these actions and confidence notes. Fill in the refs, dates and amounts, and give only the confidence that applies, with its reason. An action is a proposal for the bookkeeper, so do not write out a journal entry.

Where a row has a note, start its action with the matching words:

- "Possible prior-month item", bank row: "First look in last month's ledger, so that it is not recorded twice." Ledger row: "First look in last month's bank statement."
- "May be one transaction": "First compare it with [the other row]. They may be one transaction with a wrong amount on one side, so record or chase nothing until that is settled."

| Type | Proposed action | Confidence |
|---|---|---|
| Bank fee not in ledger | Draft an entry to bank fees for the amount, dated the bank date. A positive amount is a fee paid back. The bookkeeper sets the GST code by the registered agent's written rules. | High: the bank text names one of its own fees |
| Bank interest not in ledger | Draft an entry to interest paid, or to interest received if the amount is positive, dated the bank date. The bookkeeper sets the GST code by the registered agent's written rules. | High: the bank text names its own interest |
| Returned payment not in ledger | Find the payment or receipt that came back, then record the return against it, so that the bill or invoice shows as unpaid again. Do not record it as a new receipt or a new bill. | Medium: the return is real, and a person finds what it belongs to |
| Deposit in bank not in ledger | Ask who paid and what for, then record the receipt. Quote any invoice number in the bank text as a lead, not as the answer. | Medium: the deposit is real, its source is unknown |
| Bank payment not in ledger | Look for the supplier's bill or a missed ledger entry, and ask what it was for if neither is there. Then record it. | Medium: the payment is real, its purpose is unknown |
| Timing item (outstanding at month end) | No entry. List it as outstanding and confirm it clears early in the month after the one being closed. For an electronic payment, also check that it was released. For an older cheque, also ask whether the payee has it. | High for a cheque, medium for an older cheque or anything else |
| Duplicate ledger entry | Confirm there was one payment, then remove the duplicate. Name both refs. | High if the two descriptions match, medium if not |
| Transposed digits | Check the source document. If the ledger was mistyped, correct the ledger amount to the bank amount. If the ledger agrees with the document, the wrong amount was paid: the ledger still has to show the bank amount, and the payer or the payee is asked about the difference. State the difference. | High if the two descriptions name the same payee or cheque number, medium if not |
| Same amount, wrong date | Check the source document, then correct the ledger date to the bank date. | High if the two descriptions name the same payee or purpose, medium if not |
| No bank counterpart (not timing) | Investigate. Ask for proof that it reached or left the bank before anything is changed or reversed. For cash takings, ask who banked them and when. Do not carry it forward as outstanding. | Low: the cause is unknown |

After the table give the proof: ledger net movement, bank net movement, the difference, and one line showing the exception effects, and any rows that cleared from last month's list, adding up to that difference. Then list, where there are any, the items on last month's list that are still outstanding, and each entry set aside with its reversal. Then "Needs a person": any row the steps did not give one type, with both readings, or "none". An unknown cause is part of the proposed action and does not put a row here.

**Close status: [month], as at [As-at date]. For the firm only: it names other clients.**

A table with one row per status and its number of steps. One line of clients by state. A table with one row per client: client, close due, done, in progress, blocked, not started, state. Then each blocked step with its blocked_reason.

End with **Sources** (each file name and what was read from it), then the list from "What a person must check" below, copied as written.

## What a person must check

- [ ] The proof ties out and nothing is left unexplained.
- [ ] The closing balance on the bank statement has been agreed with the ledger. This output compares the month's movements only.
- [ ] Matching goes by amount and date, not by name. Ask for the list of pairs from pass 2 and look for two different payees.
- [ ] Each proposed action against its source document (invoice, deposit slip, cheque image) before anything changes in the ledger.
- [ ] Every "No bank counterpart" item has been investigated and is not simply carried forward.
- [ ] Last month's timing items have cleared, and this month's are looked at again next month.
- [ ] High confidence is still only a proposal. The Reviewer approves each adjustment and the Sign-off partner approves the close.
- [ ] Any close status is taken out before this goes into a client's file, because it names other clients.
- [ ] Then note in the client's file which tool was used, what for and who checked it.

## Rules

- Prepare and stage only. Never send, post, pay, lodge or delete anything, and never adjust or void an entry. With a ledger connector, read only.
- Flag uncertainty instead of guessing. If the steps do not decide a row's type, list it under "Needs a person" with both readings. Never guess a payer, a payee or a cause. Never choose a GST or tax code: the bookkeeper does that by the registered agent's written rules.
- The steps match one ledger row to one bank row. A batched deposit or a split payment shows up unmatched on both sides. If the amounts add up, say so and leave the match to a person.
- Never include tax file numbers, identity documents or their numbers, tax returns or ATO records, full bank account or card numbers, payroll files with personal details, health information, passwords, one-time codes or access keys, or anything about a suspicious matter report. If an input contains any of these, say so and leave it out of the output. An ordinary payment to the ATO is a ledger entry and may be listed.
- Say which file each figure came from, once for each group of figures or in Sources.
