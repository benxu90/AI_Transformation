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
| As-at date | today, unless the user gives one |
| Period | the month before the As-at date. In an email, write the month name alone (November). |
| Tone bands | by the highest reminders_sent among the client's items: 0 or 1 is Friendly, 2 is Direct, 3 or more is Firm |
| Ask-by date | 2 working days after the As-at date. Working days are Monday to Friday. There is no public holiday calendar. |
| Dates in emails | weekday, day and month in words: Wednesday 9 December |
| Plain words for steps | bank reconciliation: reconciling your bank account. credit card reconciliation: reconciling your credit card. payables review: reviewing your bills. receivables review: reviewing what your customers owe. payroll and super: recording your payroll and super. accruals and adjustments: month-end adjustments. |
| How to send | "Upload the files to the client portal, or reply to this email with them attached." If the firm takes files only through its portal, cut the second half. |
| Voice | plain and polite, short sentences, no jargon, no exclamation marks. Add nothing beyond the parts in the table below. |

## Inputs

1. Open document requests. CSV or spreadsheet with: client_id, document_requested, first_requested, reminders_sent, last_reminder, blocks_step.
2. Client list: client_id, client_name, contact_first_name, contact_email, close_due_day.
3. Optional: close checklist (client_id, step, status, owner_first_name). It supplies the Sender and confirms that each step is still blocked.

These are exports. A read-only connector may be able to replace them. That has not been tested, so try it on made-up records first. With an email connector, save drafts only if the user asks for that, and never send.

## Procedure

1. Load the files. Stop if a column is missing, or if a client_id in the requests is not in the client list.
2. Group the requests by client. A client with no open request gets no email.
3. If a checklist was given and it shows a request's blocks_step as done for that client, leave that item out and list it under "Check before sending" as possibly already received. An item whose step is in progress or not started stays in the email. The steps below count only the items that stay in.
4. For each client work out:
   - the tone, from the Tone bands;
   - the close due date: close_due_day in the month after the Period;
   - the Ask-by date;
   - the lateness wording: "will be late" if the Ask-by date is on or after the close due date, otherwise "may be late";
   - the sender: the Partner for a Firm email, otherwise the Sender.
5. Sort the client's items by first_requested, oldest first. Items with the same date keep their order in the file.
6. Write the email from the parts in the table below and nothing else. Name each document in the words of document_requested. Say what it holds up using the Plain words for steps. Write "item" and "this item" when there is only one. If the close due date is before the As-at date, write "were due on [close due date] and are late" in place of the due-date wording.
7. Order the drafts by tone, Firm first, then Direct, then Friendly, and within a tone by close due date, earliest first.

| Part | Friendly | Direct | Firm |
|---|---|---|---|
| Subject | Documents for your [Period] books | Reminder: [n] items still needed for your [Period] books | Action needed by [Ask-by date]: your [Period] books are on hold |
| Greeting | Hi [contact_first_name], | same | same |
| Opening | To finish your [Period] books we still need [n] items from you. | We are still missing [n] items for your [Period] books, and we cannot finish parts of the work without them. | Your [Period] books are on hold. We still need the [n] items below. The oldest request dates from [oldest first_requested]. |
| List | One line per item: "[document]. Holds up: [plain words]. First asked for: [date]." | same | same |
| Deadline | Could you send them by [Ask-by date]? | Please send them by [Ask-by date]. Your reports are due on [close due date] and [lateness wording] without these items. | Your reports are due on [close due date] and [lateness wording]. To finish them, we need these items by [Ask-by date]. |
| Call | none | none | "Would you like a ten-minute call on [the next working day after the As-at date] to go through the list?" |
| How to send | The sentence in the How to send setting, then: "Please do not type account or card numbers into an email." | same | same |
| Sign-off | [sender], [Firm] | [sender], [Firm] | [Partner], [Firm] |

## Output format

Start with one summary table, in the order from step 7. Last reminder is the latest last_reminder among the client's items, or "none". Count the age in calendar days, and write dates as in the emails.

| Client | Contact | Items | Highest reminders | Oldest request (age in days) | Last reminder | Tone | Sender | Close due |
|---|---|---|---|---|---|---|---|---|

Then one block per client, in the same order:

**[client_id] [client_name]: [tone] reminder. DRAFT, not sent.**
To: [contact_email]
From: [sender]
Subject: [subject]

[body]

Reviewer notes: how many items are included, anything left out and why (or "nothing left out"), and for a Firm email the words "partner to send".

End with "Check before sending" (items that may already be in, a client last reminded on the working day before the As-at date or later, a date in a draft that has passed or clashes with another date, and anything in the files that is missing, contradictory or too vague for the client to act on, or "none"), **Sources** (each file name and what was read from it), then the list from "What a person must check" below, copied as written.

## What a person must check

- [ ] Each item is still outstanding today. The export may be hours or days old.
- [ ] The contact and email address are the right ones for this request.
- [ ] The last reminder date. Is it too soon to write again?
- [ ] The tone suits the relationship. Soften or strengthen it by hand. The Partner reads every Firm email before it goes.
- [ ] The Ask-by date and the call day are not public holidays, and the close due date is right.
- [ ] Nothing sensitive is in the email, and the client is not asked to type sensitive details into a reply.
- [ ] Then note in the client's file which tool was used, what for and who checked it.

## Rules

- Prepare and stage only. Never send, post, pay, lodge or delete anything. Never schedule a send or mark a request as chased. A person sends each email.
- One email per client, covering all of that client's open items. Never one email per document.
- Flag uncertainty instead of guessing. Use only what is in the files. Do not invent a deadline, a fee, a penalty or a reason the client is late. Put anything unclear under "Check before sending".
- Never include tax file numbers, identity documents or their numbers, tax returns or ATO records, full bank account or card numbers, payroll files with personal details, health information, passwords, one-time codes or access keys, or anything about a suspicious matter report. Refer to a document in the words of the request, and add no identifying detail to it.
- Say which file each figure came from, in Sources.
