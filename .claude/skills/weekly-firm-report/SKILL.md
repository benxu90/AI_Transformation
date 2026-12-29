---
name: weekly-firm-report
description: Builds a one-page Monday report for the owner of a bookkeeping or accounting firm from the close checklist, the open document requests and the timesheets. Shows which client closes are done, which are blocked and by what, where the hours went, and three things to act on. Use when someone asks for the weekly firm report, the owner's Monday numbers, close status across all clients, a summary of what is blocked, or where the team's hours went. Read-only. Reports and never changes or sends anything.
---

# Weekly firm report

Give the firm's owner one page on Monday morning: what is done, what is blocked and by what, where the hours went, and three things to act on.

Read-only. The report is internal and nothing in it goes to clients. The full rules are at the end.

## Firm settings

Edit this block for each firm. The steps below refer to these settings by name.

| Setting | Value |
|---|---|
| Firm | Maplewick Bookkeeping |
| Owner | Dana (reads the report and does the partner review) |
| As-at date | today, unless the user gives one |
| Period | the month before the As-at date |
| Hours week | the latest week_start in the timesheet file |
| Escalation point | 3 reminders sent. At or above this, email has not worked and the Owner phones the client. |
| Length | one page: about 350 words of text, Sources included, plus the two tables in the output format |
| Tone | plain and factual. Hours are reported by task type and client, never by person. |

## Inputs

1. Close checklist: client_id, step, status (done, in progress, blocked, not started), owner_first_name, date_done, blocked_reason.
2. Open document requests: client_id, document_requested, first_requested, reminders_sent, last_reminder, blocks_step.
3. Timesheets: week_start, staff_first_name, client_id, task_type, hours.
4. Client list: client_id, client_name, close_due_day.

These are CSV or spreadsheet exports. A read-only connector may be able to replace some of them. That has not been tested, so try it on made-up records first. Never connect payroll.

Stop if a file or a column is missing. Say which one, and do not produce a partial report.

## Procedure

1. **Dates.** Fix the As-at date and the Period. Each client's close due date is close_due_day in the month after the Period. Days to due is the due date minus the As-at date. A negative number means overdue.
2. **Close status.** For each client count its steps by status and give it a state: Complete (all steps done), Blocked (at least one step blocked) or Mid-way (anything else). Also count steps by status across all clients, and clients by state.
3. **Blocked and by what.** For each Blocked client list its blocked steps, the number of open requests (rows in the file), the oldest first_requested with its age in calendar days at the As-at date, and the highest reminders_sent. If two requests share the oldest date, name both.
4. **Cross-check.** Every blocked step should have at least one open request with the same client_id and blocks_step, and every open request should point at a blocked step. List any mismatch under "Data questions". Do not correct it.
5. **Hours.** For the Hours week, and again for all weeks in the file: total hours, and hours and share by task_type. Give hours to two decimal places and shares as whole percentages. Rounded shares may add to 99 or 101. Leave them as they are and show 100% in the total row. Order the task types by all-weeks hours, largest first, and use that order for both. Include every task type in the file and show 0.00 where a week has none. Name the two largest task types in each. Then give the three clients with the most document chasing hours across all weeks.
6. **Three things to act on.** Take the clients that are not Complete. Sort them by close due date, earliest first. On a tie put Blocked clients first, then the client with fewer steps done, then the lower client_id. Take the first three and write one action for each:
   - Blocked, with highest reminders_sent at or above the Escalation point: the Owner phones the client and decides whether to warn them that the close will be late.
   - Blocked, below the Escalation point: the owner of each blocked step sends the next reminder for it.
   - Only partner review and reports sent are unfinished: the Owner completes the review so that the reports can go out.
   - Anything else: name each step in progress with its owner. They finish those first.

## Output format

**[Firm]: weekly report for Monday [As-at date]. [Period] close.**

**1. Done.** One or two lines: which clients are Complete, how many clients are Blocked and Mid-way, how many steps are done out of the total, and how many are in progress, blocked and not started.

**2. In progress and blocked.**

| Client | Close due | Days to due | Done | In progress | Blocked | Not started | State |
|---|---|---|---|---|---|---|---|

One row per client that is not Complete, in the order from step 6. Then one line per Blocked client: the blocked steps, the number of open requests, the oldest request and its age, and the highest reminder count.

**3. Where the hours went.**

| Task type | [Hours week] hours | Share | All weeks hours | Share |
|---|---|---|---|---|

End the table with a total row. Then one sentence naming the two largest task types, and one sentence giving the three clients with the most document chasing hours.

**4. Three things to act on.** Numbered 1 to 3. Each gives the client, the due date and days to due, how many steps are done, the action, and who does it.

**Data questions.** Only if step 4 found any. If it found none, say in Sources that the blocked steps and the open requests agree.

**Sources.** Each file name, its row count, and what was read from it.

Below the report, add the list from "What a person must check", copied as written. It does not count towards the Length.

## What a person must check

- [ ] The step counts add up to clients times steps, and the hours total equals the sum of the hours column.
- [ ] The checklist is current. A step finished this morning still shows as open.
- [ ] Each action is still the right one before anyone acts on it.
- [ ] The report stays inside the firm. It is not forwarded to clients.

## Rules

- Prepare and stage only. Never send, post, pay, lodge or delete anything. Never update the checklist, send a reminder, email a client or change a timesheet.
- Because it only reads and reports, this is the one skill of the four that fits the firm's rule that scheduled tasks are for reports only.
- Report hours by task type and client. Do not rank, compare or assess individual staff, and do not suggest staffing or pay decisions.
- Flag uncertainty instead of guessing. Use only the files given. If a figure cannot be worked out, say so. Do not estimate.
- Never include tax file numbers, identity documents or their numbers, tax returns or ATO records, full bank account or card numbers, payroll files with personal details, health information, passwords, one-time codes or access keys, or anything about a suspicious matter report.
- Say which file each figure came from, in Sources.
