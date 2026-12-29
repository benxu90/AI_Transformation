# Working session run-sheet

The working session is the first thing you sell: 90 minutes, one workflow built on the firm's own work, for $300. It lets a firm try working with you at low cost, and it gives you repeated experience of the build you will later do in audits.

With preparation and follow-up, a session earns about $98 an hour for three hours of work after the card fee. The session is the door, not the business, so the number to watch is how many sessions lead to an audit.

## Workflows that fit in 90 minutes

Choose work that meets all of these:

- One person does it at least once a week, across all the firm's clients.
- One example takes about 15 minutes or less by hand, because you time one in the session.
- Its inputs can be exported as files today, from Xero, MYOB, the bank or the practice software, or they are a list the team keeps.
- Its output is a draft or a list that a person reviews.
- It needs nothing on the "What to leave out" list in [`working-session-what-to-bring.md`](working-session-what-to-bring.md).

Four workflows fit, and each has a starter skill in the practice lab. They are the choices on your booking page. Suggest them in this order:

| Workflow | Starter skill |
|---|---|
| 1. Reminder emails for records that clients still owe, before the month end or BAS quarter | `client-document-chase` |
| 2. An explanation of what is left after the bank reconciliation, from exported files | `month-end-exceptions` |
| 3. Commentary for a client's monthly report | `report-commentary` |
| 4. A weekly report for the firm owner | `weekly-firm-report` |

Never sell plain matching. Xero's own assistant already matches the easy lines (read as a search excerpt), so the value is in explaining the rest.

Leave these out of a working session:

- Live connections to Xero or MYOB, which a workspace Owner has to add first
- Payroll and super
- BAS figures, tax returns, ATO records, and any choice of a GST or tax code
- Anything that sends, pays, posts or lodges

The audit leaves out the last three as well.

## Booking a session

**The usual way is your booking page.** The firm picks a time, ticks the box for the session terms and pays the $300 by card. Within one working day, send it the email under "After each booking" in [`booking-setup.md`](booking-setup.md).

**The fallback is email.** Use it until the page is ready, or when a firm finds no time that suits or wants to pay by bank transfer. Send one email that does three things:

> **Subject:** Your working session on [day and date]
>
> Hi [Name],
>
> Our working session is on [day, date and time], by video call: [link]. I'll hold the time once I have your "I agree" and your payment.
>
> **Terms.** The session terms are attached. Please reply "I agree" to accept them.
>
> **Payment.** The fee is $300 in Australian dollars. [GST line] [Payment link, or "My invoice is attached."]
>
> **What to bring.** The attached note says who should attend and how to prepare three examples. I'll also send a small starter file to load before the session.
>
> [Your name]

- **Terms:** attach the Word copy of the session terms from [`contracts/word/`](../contracts/word/). Fill in every bracket first, and check that the "Draft" line and every `[LAWYER]` note are gone. The tick at booking, or a reply of "I agree", is the acceptance.
- **Payment:** never add a card fee. After a bank transfer, send a receipt yourself, because the law asks for one on anything over $75. Step 1 of [`booking-setup.md`](booking-setup.md) says which invoice to send, and why each $300 becomes $330 if you are registered for GST.
- **What to bring:** attach the Word copy of [`working-session-what-to-bring.md`](working-session-what-to-bring.md) from `word/`.

**If the lawyer's review is not back when your first session is due,** move the session and do not take the payment. The draft terms say not to use them before a review.

## Two days before

- [ ] Terms accepted, and payment received
- [ ] Workflow chosen, and three examples being prepared: sample data, records that nobody could link to a client, or records of a client who has agreed in writing
- [ ] Any tax or GST rule the work needs, written down by the firm's registered agent
- [ ] The person who does the work will attend, and will operate Claude from their own seat
- [ ] Starter skill sent as a ZIP file, with its sample files and a sentence to try. They have uploaded it, switched it on and run it once.
- [ ] On a Team plan, the settings list below sent to the workspace Owner
- [ ] You know whether they have asked for a recording
- [ ] Matching practice-lab exercise rehearsed the day before
- [ ] Screen sharing tested

**Getting the skill into their account.** The ZIP files are in `practice_lab/skill-zips/`. The table in [`practice_lab/README.md`](../practice_lab/README.md) says which sample files and which sentence to send with each one. A person adds a skill by uploading the ZIP and then switching it on. On Team plans this was on by default when last checked, and an Owner can check it under "Organization settings". The menu names have changed more than once, so read the current steps in `launch_kit/product-facts.md` and try them in your own account first. If the install fails on the day it eats your build time, which is why they do it beforehand.

## Whose account, and who drives

Build in the firm's own Claude account, with the firm's person sharing their screen and operating it. You guide. A Team workspace is best.

- **Never sign in with their login, and do not take remote control of their screen.** Anthropic's seat rules say only the assigned person may use a seat. Nobody shares a myID login either, and the ATO's online services stay closed.
- **The firm's registered agent decides every tax and GST rule,** in writing, before the workflow uses it. Put the rule in exactly as they wrote it. You never choose a GST code or say how a rule applies. If the firm has no registered agent, pick work that needs no such rule.
- **The firm has only a personal plan.** Use only sample data or records that nobody could link to a client, and have them turn off model training in settings first.
- **The firm has no account, or cannot share examples.** Share your own screen and build on the practice-lab sample data, then hand over the files. The test needs three examples. The lab has three for reminder emails (one for each client on the list), two for the reconciliation, and one each for the commentary and the weekly report. Make the missing ones beforehand: change a few rows in a copy and note the right result. Say in the summary that the timings come from sample data.

Identifiable client data never goes into your own account.

## Before minute 0: settings that start switched on

A new Team workspace starts with these switched on. Go through them with the workspace Owner, the person who runs the firm's Claude account and makes any change. All were read on Anthropic's pages on 29 December 2026. The full list, with the place of each setting, is in `launch_kit/product-facts.md`. Defaults change, so open the link before you rely on one.

| Setting | Ask the Owner to |
|---|---|
| [Claude Duet](https://claude.com/changelog/claude-duet-out-of-research-preview), an agent that can act without asking first | Switch it off |
| [Microsoft 365 write tools](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector), if the firm uses that connector | Set each one to "Blocked" |
| [Google connectors](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors), in many new workspaces | Switch them off until the firm approves them |
| [Claude in Chrome](https://support.claude.com/en/articles/13065128-claude-in-chrome-admin-controls) and, in the [built-in browser](https://support.claude.com/en/articles/16635803-set-up-browser-use-in-claude-cowork-for-team-and-enterprise-plans), "cookie import" and one-time sign-in codes. They let Claude work in pages a person is signed in to. | Switch them off |
| [Email invitations](https://support.claude.com/en/articles/16994751-artifacts-admin-guide-for-team-and-enterprise-plans) that share an artifact outside the firm | Switch them off |
| [Publishing skills](https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization) to the whole firm, which starts on "Open" | Decide who may publish |
| [Invite links](https://support.claude.com/en/articles/13133750-manage-members-on-team-and-enterprise-plans), which can add a paid seat | Switch them off |
| ["Automatically approve" mode](https://support.claude.com/en/articles/13455879-use-claude-cowork-on-team-and-enterprise-plans), which is open to every member | Switch it off |

One more request: switch off ["Rate chats"](https://support.claude.com/en/articles/10504844-manage-user-feedback-settings-on-team-and-enterprise-plans). A thumbs-up or thumbs-down sends feedback to Anthropic.

## The 90 minutes

| Minutes | Step | What happens |
|---|---|---|
| 0–5 | Set up | Agree the goal in one sentence. Restate the data rule: "A client's records go into an AI tool, or in front of me, only after that client has agreed." Only if the firm asked for a recording, ask "Is everyone happy for me to record this?" and wait for each yes. |
| 5–20 | Watch | They do the task once, the way they do it today, on the first example. Time it, and write down each step as they talk. |
| 20–35 | Write the procedure | Turn the steps into a written procedure together. Agree what a person must check every time, and what goes in the client's file: which tool was used, what for and who checked it. |
| 35–65 | Build | Put their procedure and settings into the starter skill, the way described below. Run it on the first example and fix what fails, saying aloud what you are changing. |
| 65–80 | Test | Run it untouched on the second and third examples. Compare each with the result they know is right. Time each run, review included. Note every failure. |
| 80–90 | Wrap up | Show how to run it tomorrow. Say what it cannot do. They download the finished skill and send you a copy, once you have both checked that no client's details are in it. Agree one next step. |

**Getting their procedure into the skill.** The skill is already in the firm's account, so the firm's person changes it there:

1. They open a new chat, paste in the written procedure and ask Claude to put it, and the settings, into the starter skill.
2. The skill's file opens beside the chat. You both read the change. To correct a line, they highlight it, choose "Edit with Claude" and say what they want ([Anthropic's steps](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills), read on 29 December 2026).
3. They save it, start a new chat and run it on the first example.

If that does not work on the day, put the procedure into your own copy of the starter `SKILL.md`, with no client's details in it. Zip its folder and send it. They delete the first one and upload yours. Rehearse both ways in your own account before your first session, because nobody has tested either.

## If something that must stay out appears

For example a tax file number in a header row, a payslip in an open tab, or a record of a client who has not agreed. In this order:

1. **Stop the screen share,** theirs or yours, and any recording.
2. **Say what you saw,** without reading it out: "That file shows a tax file number."
3. **Do not save it,** copy it or write it down.
4. **Close the chat or the file.** Carry on in a new chat, with a clean example or sample data.
5. **Tell the firm in writing the same day:** what appeared, where, and what you both did. Leave the detail itself out.

The firm and its adviser decide what happens to the old chat and who else must be told. Delete any recording that shows it, and the video service's copy too.

## Within 24 hours

The terms promise two business days. Aim for one.

- [ ] Send the workflow file, a one-page summary, and the recording if they asked for one. Note the date to delete your copy and the video service's copy.
- [ ] Update the row in your pipeline sheet.
- [ ] Send the follow-up message. Offer the audit only if the session went well.
- [ ] Ask for one line of feedback and one introduction.

The summary covers:

- What was built and how to run it
- The reviewer's checklist, with the short record for the client's file
- Each failure seen and what was changed
- The timings, described exactly: one timing by hand while they talked you through it, and two timings with the workflow. Add this sentence: "One timing against two is not a measurement."

## When it goes wrong

- **The build is not working by minute 60.** Stop building. Finish the written procedure and the reviewer's checklist, which are useful without the workflow. Then let the firm choose: you complete the workflow within 48 hours, or you refund the fee.
- **They ask you a tax question.** "Which GST code is this?" is one for their registered agent. Have the workflow flag the line for a person, and carry on.
- **The output is wrong and you cannot see why.** Say so. Do not explain it away or show a result you edited by hand.
- **The person who does the work is absent.** Reschedule. An owner describing someone else's task gives you the wrong procedure.

## The refund promise

Use one sentence everywhere, word for word:

> If the workflow has not run on at least one example by the end of the session, tell me within seven days and I will refund the $300.

Where you explain it in full, add "This is in addition to your rights under the Australian Consumer Law."

The promise is a suggestion. Keep it only if you will honour it. The firm's legal rights apply either way, so never write "no refunds".

## The credit towards the audit

Use one sentence here too, word for word:

> If you go on to the audit, the $300 comes off its price.

Take it off the first half of the audit fee. Each audit takes one credit, each session fee counts once, and a fee you refunded does not count.

## Notes

- **Recording.** The promise is "I record only if you ask for it and everyone on the call has said yes." Ask again when someone joins late, and count an AI note-taker as a recording. Several states and territories need everyone's agreement to record a private conversation (read as a search excerpt on 29 December 2026).
- **Your first three sessions.** Run them with people who know you, and say they are among your first. Ask them where it dragged.
- **Good weeks to offer** are in [`outreach-messages.md`](outreach-messages.md), under "How many, and when".
