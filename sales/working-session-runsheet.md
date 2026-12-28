# Working session run-sheet

The working session is the first thing you sell: 90 minutes, one workflow built on the firm's own work, for $200. It lets a firm try working with you at low cost, and it gives you repeated experience of the build you will later do in audits.

Plan on three hours of your time for each session, counting preparation and follow-up. That is about $67 an hour. The session is the door, not the business, so the number to watch is how many sessions lead to an audit.

## Workflows that fit in 90 minutes

Choose work that meets all of these:

- It recurs at least weekly, counting all the firm's clients, and one person does it.
- Its inputs can be exported as files today.
- Its output is a draft or a list that a person reviews.
- It needs no data from the off-limits group in the policy.

Four workflows fit, and each has a starter skill in the practice lab:

| Workflow | Starter skill |
|---|---|
| Reminder emails for missing client documents | `client-document-chase` |
| Reconciliation exceptions from exported files | `month-end-exceptions` |
| Commentary for a monthly client report | `report-commentary` |
| A weekly report for the firm owner | `weekly-firm-report` |

Leave these out of a working session:

- Live connections to the ledger, which need an administrator's approval
- Payroll
- Anything involving tax-return information
- Anything that sends, pays, posts or files

The audit leaves out the last three as well.

## Booking a session

When a firm says yes, send one email that does three things:

> **Subject:** Your working session on [date]
>
> Hi [Name],
>
> This confirms our working session on [date and time], by video call: [link].
>
> **Terms.** The session terms are attached. Please reply "I agree" to confirm.
>
> **Payment.** The fee is $200. [Payment link, or "My invoice is attached."]
>
> **What to bring.** The attached note says who should attend and how to prepare three examples. I'll also send a small file to install before the session.
>
> [Your name]

- **Terms:** attach [`contracts/working-session-terms.md`](../contracts/working-session-terms.md) once your attorney has reviewed it. A reply of "I agree" is the acceptance.
- **Payment:** use an invoice or a payment link from a tool you already have.
- **What to bring:** attach [`working-session-what-to-bring.md`](working-session-what-to-bring.md).

If the attorney's review is not back when your first session is due, the decision is yours. The terms set the data rules and limit your liability, and without them you rely on goodwill and on the email. Your first sessions are with people who know you, on records with client details removed, which keeps the stakes low. Ask the attorney for a quick view if you are unsure.

## Two days before

- [ ] "I agree" received, and payment received
- [ ] Workflow chosen, and three examples being prepared
- [ ] The person who does the work will attend, and will operate Claude from their own seat
- [ ] Starter skill sent as a ZIP file, with its sample files and a sentence to try. They have uploaded it, switched it on and run it once.
- [ ] Recording agreed or declined
- [ ] Matching practice-lab exercise rehearsed the day before
- [ ] Screen sharing tested

**Getting the skill into their account.** The ZIP files are in `practice_lab/skill-zips/`. The table in [`practice_lab/README.md`](../practice_lab/README.md) says which sample files and which sentence to send with each one. A person adds a skill by uploading the ZIP and then switching it on. On Team plans this was on by default when last checked, and an Owner can check it under Organization settings. The menu names have changed more than once, so read the current steps in `launch_kit/product-facts.md` and try them in your own account first. If the install fails on the day it eats your build time, which is why they do it beforehand.

## Whose account, and who drives

Build in the firm's own Claude account, with the firm's person sharing their screen and operating it. You guide. A Team workspace is best.

- **Never sign in with their login, and do not take remote control of their screen.** Anthropic's seat rules say only the assigned person may use a seat.
- **The firm has only a personal plan.** Use sample data or records with client details removed, and have them turn off model training in settings first.
- **The firm has no account, or cannot share examples.** Share your own screen and build on the practice-lab sample data, then hand over the files.

Identifiable client data never goes into your own account.

## The 90 minutes

| Minutes | Step | What happens |
|---|---|---|
| 0–5 | Set up | Agree the goal in one sentence. Restate the data rules. Confirm whether you are recording. |
| 5–20 | Watch | They do the task once, the way they do it today, on the first example. Time it, and write down each step as they talk. |
| 20–35 | Write the procedure | Turn the steps into a written procedure together. Agree what a person must check every time. |
| 35–65 | Build | Start from the starter skill. Put their procedure and settings into it. Run it on the first example and fix what fails, saying aloud what you are changing. |
| 65–80 | Test | Run it untouched on the second and third examples. Compare each with the result they know is right. Time each run, review included. Note every failure. |
| 80–90 | Wrap up | Show how to run it tomorrow. Say what it cannot do. Agree one next step. |

## Within 24 hours

The terms promise two business days. Aim for one.

- [ ] Send the workflow file, a one-page summary, and the recording if they wanted one.
- [ ] Update the row in your pipeline sheet.
- [ ] Send the follow-up message. Offer the audit only if the session went well.
- [ ] Ask for one line of feedback and one introduction.

The summary covers:

- What was built and how to run it
- The reviewer's checklist
- Each failure seen and what was changed
- The timings, described exactly: one timing by hand while they talked you through it, and two timings with the workflow. Add this sentence: "One timing against two is not a measurement."

## When it goes wrong

- **The build is not working by minute 60.** Stop building. Finish the written procedure and the reviewer's checklist, which are useful without the workflow. Then let the client choose: you complete the workflow within 48 hours, or you refund the fee.
- **Sensitive data appears on screen.** Stop, remove it, and restate the rule. Edit it out of any recording before you send it.
- **The output is wrong and you cannot see why.** Say so. Do not explain it away or show a result you edited by hand.
- **The person who does the work is absent.** Reschedule. An owner describing someone else's task gives you the wrong procedure.

## The refund promise

Use one sentence everywhere, word for word:

> If the workflow has not run on at least one example by the end of the session, tell me within seven days and I will refund the $200.

It is a suggestion. Keep it only if you will honor it.

## The credit toward the audit

Use one sentence here too, word for word:

> If you go on to the audit, the $200 comes off its price.

Take it off the first half of the audit fee. Each audit takes one credit, each session fee counts once, and a fee you refunded does not count.

## Notes

- **Recording.** Record only if they agree, and ask again at the start. Some US states require everyone on a call to consent to recording. This is general knowledge, not from the research, so check the rule where you and the client are.
- **Your first three sessions.** Run them with people who know you, and say they are among your first. Ask them where it dragged.
