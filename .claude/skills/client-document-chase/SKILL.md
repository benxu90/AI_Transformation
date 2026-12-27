---
name: client-document-chase
description: Drafts one reminder email per client covering every document that client still owes for the month-end close, with the tone stepping up as the number of reminders already sent rises. Use when someone asks to chase clients for missing statements, receipts or other documents, to draft document reminders or follow-ups, or to see what clients still owe a bookkeeping or accounting firm. Produces drafts for a person to review and send. Never sends anything.
---

# Client document chase

Turn the firm's list of open document requests into one reminder email per client, ready for a person to review and send, so that nobody writes the same chasing email by hand.

Drafts only. A person reads, edits and sends each email. The full rules are at the end.

## Firm settings

Edit this block for each firm. The steps below refer to these settings by name.

| Setting | Value |
|---|---|
| Firm | Maplewick Bookkeeping |
| Partner | Dana (signs every Firm email) |
| Sender | for Friendly and Direct emails, the owner of the client's first blocked step in the close checklist. With no checklist or no blocked step, write "sender to be confirmed". |
| As-of date | today, unless the user gives one |
| Period | the month before the As-of date. In an email, write the month name alone (November). |
| Tone bands | by the highest reminders_sent among the client's items: 0 or 1 is Friendly, 2 is Direct, 3 or more is Firm |
| Ask-by date | 2 working days after the As-of date. Working days are Monday to Friday. There is no holiday calendar. |
| Dates in emails | weekday, month and day in words: Wednesday, December 9 |
| Plain words for steps | bank reconciliation: reconciling your bank account. credit card reconciliation: reconciling your credit card. payables review: reviewing your bills. receivables review: reviewing what your customers owe. payroll entries: recording your payroll. accruals and adjustments: month-end adjustments. |
| How to send | reply to this email with the files attached, or upload them to the client portal |
| Voice | plain and polite, short sentences, no jargon, no exclamation marks. Add nothing beyond the parts in the table below. |

## Inputs

1. Open document requests. CSV or spreadsheet with: client_id, document_requested, first_requested, reminders_sent, last_reminder, blocks_step.
2. Client list: client_id, client_name, contact_first_name, contact_email, close_due_day.
3. Optional: close checklist (client_id, step, status, owner_first_name). It supplies the Sender and confirms that each step is still blocked.

With a practice-management or ledger connector such as QuickBooks or Xero, the same steps run read-only on live data. With an email connector, save drafts and nothing more.

## Procedure

1. Load the files. Stop if a column is missing, or if a client_id in the requests is not in the client list.
2. Group the requests by client. A client with no open request gets no email.
3. If a checklist was given and it shows a request's blocks_step as done for that client, leave that item out and list it under "Check before sending" as possibly already received.
4. For each client work out:
   - the tone, from the Tone bands;
   - the close due date: close_due_day in the month after the Period;
   - the Ask-by date;
   - the lateness wording: "will be late" if the Ask-by date is on or after the close due date, otherwise "may be late";
   - the sender: the Partner for a Firm email, otherwise the Sender.
5. Sort the client's items by first_requested, oldest first. Items with the same date keep their order in the file.
6. Write the email from the parts in the table below and nothing else. Name each document in the words of document_requested. Say what it holds up using the Plain words for steps. Write "item" when there is only one. If the close due date is before the As-of date, write "were due on [close due date] and are late" in place of the due-date wording.
7. Order the drafts by tone, Firm first, then Direct, then Friendly, and within a tone by close due date.

| Part | Friendly | Direct | Firm |
|---|---|---|---|
| Subject | Documents for your [Period] books | Reminder: [n] items still needed for your [Period] books | Action needed by [Ask-by date]: your [Period] books are on hold |
| Greeting | Hi [contact_first_name], | same | same |
| Opening | To finish your [Period] books we still need [n] items from you. | We are still missing [n] items for your [Period] books, and we cannot finish parts of the work without them. | Your [Period] books are on hold. We still need the [n] items below. The oldest request dates from [oldest first_requested]. |
| List | One line per item: the document, what it holds up, and the date it was first asked for. | same | same |
| Deadline | Could you send them by [Ask-by date]? | Please send them by [Ask-by date]. Your reports are due on [close due date] and [lateness wording] without these items. | We need them by [Ask-by date]. Your reports are due on [close due date] and [lateness wording]. |
| Call | none | none | Offer a ten-minute call on the next working day after the As-of date to go through the list. Name the day. |
| How to send | The How to send setting, then: "Please do not type account or card numbers into an email." | same | same |
| Sign-off | [sender], [Firm] | [sender], [Firm] | [Partner], [Firm] |

## Output format

Start with one summary table, in the order from step 7. Last reminder is the latest last_reminder among the client's items, or "none".

| Client | Contact | Items | Highest reminders | Oldest request (age in days) | Last reminder | Tone | Sender | Close due |
|---|---|---|---|---|---|---|---|---|

Then one block per client, in the same order:

**[client_id] [client_name]: [tone] reminder. DRAFT, not sent.**
To: [contact_email]
From: [sender]
Subject: [subject]

[body]

Reviewer notes: how many items are included, anything left out and why, and for a Firm email the words "partner to send".

End with "Check before sending" (items that may already be in, or "none"), **Sources** (each file name and what was read from it), then the list from "What a person must check" below, copied as written.

## What a person must check

- [ ] Each item is still outstanding today. The export may be hours or days old.
- [ ] The contact and email address are the right ones for this request.
- [ ] The Last reminder date. Hold the draft if the client was contacted in the last day or two.
- [ ] The tone suits the relationship. Soften or strengthen it by hand. The Partner reads every Firm email before it goes.
- [ ] The Ask-by date and the call day are not public holidays, and the close due date is right.
- [ ] Nothing sensitive is in the email, and the client is not asked to send sensitive details by email.

## Rules

- Prepare and stage only. Never send, post, pay, file or delete anything. Never schedule a send or mark a request as chased. A person sends each email.
- One email per client, covering all of that client's open items. Never one email per document.
- Flag uncertainty instead of guessing. Use only what is in the files. Do not invent a deadline, a fee, a penalty or a reason the client is late. Put anything unclear under "Check before sending".
- Never include tax-return information, Social Security numbers, full account or card numbers, payroll records with personal identifiers, health information, or passwords and access keys. Refer to a document in the words of the request, and add no identifying detail to it.
- Say which file each figure came from.
