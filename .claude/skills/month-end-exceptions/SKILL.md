---
name: month-end-exceptions
description: Reconciles a client's cash ledger export against its bank statement export for one month and lists every exception with a proposed action and a confidence note, then summarizes where each client's month-end close stands from the close checklist. Use when someone asks for a bank reconciliation, month-end exceptions, unmatched or missing transactions, a reconciliation discrepancy, outstanding checks, or a close-status summary at a bookkeeping or accounting firm. Prepares work for a bookkeeper to review. Never posts, adjusts or deletes anything.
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
| Fee words | FEE, SERVICE CHARGE, SVC CHG |
| Amount match | exact, to the cent |
| Reviewer | the bookkeeper who owns the client's bank reconciliation step |
| Sign-off | Dana (partner) |
| As-of date | today, unless the user gives one |

## Inputs

1. Cash ledger export for one client, one bank account and one month. CSV or spreadsheet with: date, ref, description, amount (deposits positive, payments negative).
2. Bank statement export for the same account and month: date, description, amount (same signs).
3. Optional: close checklist (client_id, step, status, owner_first_name, date_done, blocked_reason) and client list (client_id, client_name, close_due_day).
4. Optional: last month's list of outstanding items.

With a ledger connector such as QuickBooks or Xero, the same steps run read-only on live data in place of the ledger export.

Stop and say what is wrong if a column is missing, the signs look reversed, or the two files cover different months or accounts. For more than one client, run steps 1 to 7 once per client.

## Procedure

Compare amounts to the cent. Every row must end up either matched or in exactly one exception, and a row is never used twice.

1. **Load and total.** For each file note the row count, the first and last date, and the net movement (the sum of the amount column).
2. **Prior-month items.** If an outstanding list was given, pair each item with the bank row of the same amount and set both aside. If none was given, say so in the output.
3. **Pass 1, exact.** Take the ledger rows in file order. Match each to the first unused bank row with the same amount and the same date.
4. **Pass 2, date window.** Take the remaining ledger rows in file order. Match each to an unused bank row with the same amount and a date within the Date window, before or after. A gap of exactly the Date window is inside it: with 5 days, the 13th and the 18th match. If several qualify, take the closest date, then the earliest.
5. **Pass 3, likely errors.** Test the rows still unmatched in this order:
   - a. Same amount, wrong date: an unmatched ledger row and an unmatched bank row with the same amount, dated further apart than the Date window.
   - b. Transposed digits: an unmatched ledger row and an unmatched bank row with the same sign, dated within the Date window, whose amounts are the same digits with two adjacent digits swapped (927.60 and 972.60). The difference is always divisible by 9.
   - c. Duplicate ledger entry: an unmatched ledger row with the same amount as another ledger row dated within the Date window. If both are unmatched, flag the later one.
6. **Classify what is left.** Each remaining row is an exception on its own:
   - Bank row whose description contains one of the Fee words: Bank fee not in ledger.
   - Any other bank row with a positive amount: Deposit in bank not in ledger.
   - Any other bank row with a negative amount: Bank payment not in ledger.
   - Ledger row dated in the last days of the month, counting the Date window back from month end (for November and 5 days: the 26th to the 30th): Timing item (outstanding at month end).
   - Ledger row dated earlier than that: No bank counterpart (not timing).
   - If no outstanding list was given, add the note "possible prior-month item" to any bank-only exception dated in the first days of the month, counting the Date window forward from the 1st.
7. **Proof.** Ledger net movement minus bank net movement must equal the sum of the exception effects. The effect of an exception is its ledger amount minus its bank amount, with a missing side counted as zero. If the two figures differ, recheck from step 3. Never present a result that fails the proof without saying so and giving the unexplained amount.
8. **Close status.** If a checklist was given: count steps by status across all clients. Give each client a state: Complete (all steps done), Blocked (at least one step blocked) or Mid-way (anything else). Each close due date is close_due_day in the month after the month being closed.

## Output format

**Reconciliation: [client], [month]**

Three lines first: rows, date range and net movement for each file; how many pairs matched in pass 1, how many in pass 2, and how many exceptions there are; whether a prior-month outstanding list was given. If a close checklist was given, add a fourth line naming the Reviewer.

| # | Type | Ledger entry | Bank line | Proposed action (needs approval) | Confidence |
|---|---|---|---|---|---|

Sort by the ledger date, or by the bank date where there is no ledger entry. Write a ledger entry as date, ref, description, amount and a bank line as date, description, amount. A missing side is "none". Use these actions and confidence notes:

| Type | Proposed action | Confidence |
|---|---|---|
| Bank fee not in ledger | Draft an entry to bank charges for the amount, dated the bank date. | High |
| Deposit in bank not in ledger | Ask who paid and what for, then record the receipt. Quote any invoice number in the bank text as a lead, not as the answer. | Medium: the deposit is real, its source is unknown |
| Bank payment not in ledger | Ask what it was for, then record it. | Medium |
| Timing item (outstanding at month end) | No entry. List it as outstanding and confirm it clears early next month. | High for a check, medium otherwise |
| Duplicate ledger entry | Confirm there was one payment, then remove the duplicate. Name both refs. | High if the two descriptions match, medium if not |
| Transposed digits | Check the source document, then correct the ledger amount to the bank amount. State the difference. | High if the two descriptions name the same payee or check number, medium if not |
| Same amount, wrong date | Check the source document, then correct the ledger date to the bank date. | High if the two descriptions name the same payee or purpose, medium if not |
| No bank counterpart (not timing) | Investigate. Ask for proof that it reached or left the bank. Do not carry it forward as outstanding. | Low: the cause is unknown |

After the table give the proof: ledger net movement, bank net movement, the difference, and one line showing the exception effects adding up to that difference. Then "Needs a person": any row the steps did not settle, with both readings, or "none".

**Close status: [month], as of [As-of date]**

A table of steps by status. One line of clients by state. A table with one row per client: client, close due, done, in progress, blocked, not started, state. Then each blocked step with its blocked_reason.

End with **Sources** (each file name and what was read from it), then the list from "What a person must check" below, copied as written.

## What a person must check

- [ ] The proof ties out and nothing is left unexplained.
- [ ] Each proposed action against its source document (invoice, deposit slip, check image) before anything changes in the ledger.
- [ ] Every "No bank counterpart" item has been investigated and is not simply carried forward.
- [ ] Last month's timing items have cleared, and this month's are looked at again next month.
- [ ] High confidence is still only a proposal. The Reviewer approves each adjustment and the Sign-off partner approves the close.

## Rules

- Prepare and stage only. Never send, post, pay, file or delete anything, and never adjust or void an entry. With a ledger connector, read only.
- Flag uncertainty instead of guessing. If a row fits two types, or the steps do not decide it, list it under "Needs a person" with both readings. Never guess a payer, a payee or a cause.
- The steps match one ledger row to one bank row. A batched deposit or a split payment shows up unmatched on both sides. If the amounts add up, say so and leave the match to a person.
- Never include tax-return information, Social Security numbers, full account or card numbers, payroll records with personal identifiers, health information, or passwords and access keys. If an input contains any of these, say so and leave it out of the output.
- Say which file each figure came from.
