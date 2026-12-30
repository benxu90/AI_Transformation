# Working session run-sheet

The working session is the first thing you sell: 90 minutes, one workflow built on the business's own work, for $300. It lets a business try working with you at low cost, and it gives you repeated experience of the build you will later do in audits.

With preparation and follow-up, a session earns about $98 an hour for three hours of work after the card fee. The session only opens the door, so the number to watch is how many sessions turn into an audit.

## Workflows that fit in 90 minutes

Choose work that meets all of these:

- One person does it, or should be doing it, at least once a week, or every month for the newsletter.
- One example takes about 15 minutes or less by hand, because you time one in the session.
- It starts from files that the business can export or copy today.
- It ends in a draft or a list that someone checks.
- Any price in it comes from a written price guide, and any customer that a post or newsletter names, quotes or pictures has said yes in writing.
- It needs nothing on the "What to leave out" list in [`working-session-what-to-bring.md`](working-session-what-to-bring.md).

Four jobs fit, and each has a starter workflow in the practice lab. They are the choices on your booking page. Suggest them in this order:

| Job | Starter workflow |
|---|---|
| 1. Replies to new enquiries | `new-enquiry-replies` |
| 2. Follow-ups on open quotes | `quote-follow-ups` |
| 3. The newsletter and posts | `newsletter-from-jobs` |
| 4. The Monday report | `monday-sales-report` |

The same note says what one past example is for each job. Never sell these jobs as your invention: Anthropic's Small Business plugin already does versions of them, and [`conversation-guide.md`](conversation-guide.md) has the answer to give.

Leave these out of a working session:

- Live connections to a mailbox or a customer database, which a workspace Owner has to add first
- Cold outreach, and bought or scraped lists
- Advertising accounts
- Changes to a website
- Anything that sends, posts, spends or changes a price by itself

The audit leaves out the last four as well. If the business sells to households, a workflow drafts emails and not calls, until your lawyer has answered the question on uninvited sales.

## Booking a session

**The usual way is your booking page.** The business picks a time, ticks the box for the session terms and pays the $300 by card. Within 24 hours, at weekends too, send it the email under "After each booking" in [`booking-setup.md`](booking-setup.md).

**The fallback is email.** Use it until the page is ready, or when a business finds no time that suits or wants to pay by bank transfer. Send one email that does three things:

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

## By the day before

- [ ] Terms accepted, and payment received
- [ ] Job chosen, and three past examples ready, each with what was really sent, published or reported, or with what should have been if nobody does the job today
- [ ] The examples are sample data or records that nobody could link to a person. For customers' records, you have seen the written decision, and only the columns the job needs are in them.
- [ ] The written price guide, if the replies state a price, and a written yes from each customer that a post or newsletter names, quotes or pictures
- [ ] The person who does the work will attend, and will operate Claude from their own seat
- [ ] Starter workflow sent as a ZIP file, with its sample files and a sentence to try. They have uploaded it, switched it on and run it once.
- [ ] On a Team plan, the settings list below sent to the workspace Owner, who will join 15 minutes early
- [ ] You know whether they have asked for a recording
- [ ] Matching practice-lab exercise rehearsed
- [ ] Screen sharing tested

**The written decision** is one page, signed by the owner or general manager. It says which customer details may go into Claude and in front of you, for which job and on which plan; that the business has read its own privacy policy and the note beside its web form; and who decided, and when. Never write it for them, and never say that it is enough. Phone numbers, addresses and email addresses stay out unless it lets them in.

**Getting the workflow into their account.** The ZIP files are in `practice_lab/skill-zips/`. The table in [`practice_lab/README.md`](../practice_lab/README.md) says which sample files and which sentence to send with each one. Claude calls such a file a skill. A person uploads the ZIP and then switches it on. On Team plans skills were on by default when last checked, and an Owner can check it under "Organization settings". The menu names have changed more than once, so read the current steps in `launch_kit/product-facts.md` and try them in your own account first. An upload that fails on the day eats your build time.

## Whose account, and who drives

Build in the business's own Claude account, with the business's person sharing their screen and operating it. You guide. A Team workspace is best.

- **Never sign in with their login, and do not take remote control of their screen.** Anthropic's seat rules say only the assigned person may use a seat. Their mailbox, website and social media accounts stay closed too.
- **The business decides who it may write to and what it may claim.** Never say that a message, a claim, a price or a list is lawful. Say: "I am not a lawyer. Your business decides who it may write to and what it may claim, and asks its own adviser when it is not sure."
- **The business has only a personal plan.** Use only sample data, or records that nobody could link to a person. Have them switch off model training in settings first, because it is on there by default.
- **The business has no account, or cannot share examples.** Share your own screen, build on the practice-lab sample data, then hand over the files.
- **On sample data, the test still needs three examples.** Split the 14 enquiries or the 32 open quotes into three groups, keeping one person's messages together, or use the three finished jobs that the answer key picks. The lab has only one Monday report, so make two more beforehand: change a few rows in a copy and note the right result. Say in the summary that the timings come from sample data.
- **The newsletter needs smaller settings.** The starter workflow wants three jobs, each with a comment that may be quoted, and one example is one job. First set "Newsletter" and "Posts" to one story, and "Which stories" to the job in the file. Rehearse that on one row of `finished-jobs.csv`, because no run has tried it.

Identifiable customer data never goes into your own account.

## Before minute 0: settings that start switched on

In the 15 minutes before the start, go through these with the workspace Owner, the person who runs the business's Claude account and makes any change. The first row is the lock behind your promise that a person approves everything. The rest start switched on in a new Team workspace. The first row was read on Anthropic's pages on 30 December 2026, the rest on 29 December 2026. The full list, with the place of each setting, is in `launch_kit/product-facts.md`. Defaults change, so open the link before you rely on one.

| Setting | Ask the Owner to |
|---|---|
| [Connector tools](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities) that send, reply, forward, invite people to a meeting, publish or schedule a post, change an ad, spend, share or delete. In [Microsoft 365](https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector), "send draft" and "automatic replies" are tools of their own. | Set each one to "Blocked" for everyone |
| [Claude Duet](https://claude.com/changelog/claude-duet-out-of-research-preview), an agent that can act without asking first | Switch it off |
| [Google connectors](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors), in many new workspaces | Switch them off until the business approves them |
| [Claude in Chrome](https://support.claude.com/en/articles/13065128-claude-in-chrome-admin-controls) and, in the [built-in browser](https://support.claude.com/en/articles/16635803-set-up-browser-use-in-claude-cowork-for-team-and-enterprise-plans), "cookie import" and one-time sign-in codes. They let Claude work in pages a person is signed in to, such as a mailbox or a social media account. | Switch them off |
| [Email invitations](https://support.claude.com/en/articles/16994751-artifacts-admin-guide-for-team-and-enterprise-plans) that share an artifact outside the business | Switch them off |
| [Publishing skills](https://support.claude.com/en/articles/13119606-provision-and-manage-skills-for-your-organization) to the whole business, which starts on "Open" | Decide who may publish |
| [Invite links](https://support.claude.com/en/articles/13133750-manage-members-on-team-and-enterprise-plans), which can add a paid seat | Switch them off |
| ["Automatically approve" mode](https://support.claude.com/en/articles/13455879-use-claude-cowork-on-team-and-enterprise-plans), called Auto in the newer layout, which is open to every member | Switch it off |

Watch the Owner set the first row, and write down the date. "Wait for my approval" in a workflow is not a lock, and nobody here has tested whether "Always ask" stops Claude in Auto mode. Do not connect a tool that has no such setting. If one tool both drafts and publishes, block it, and a person copies the text across.

One more request: switch off ["Rate chats"](https://support.claude.com/en/articles/10504844-manage-user-feedback-settings-on-team-and-enterprise-plans). A thumbs-up or thumbs-down sends feedback to Anthropic.

## The 90 minutes

| Minutes | Step | What happens |
|---|---|---|
| 0–5 | Set up | Agree the goal in one sentence. Restate the rule on data: "Your customers' details go into an AI tool, or in front of me, only after your business has checked its privacy policy and decided in writing which details may go in." Only if the business asked for a recording, ask "Is everyone happy for me to record this?" and wait for each yes. |
| 5–20 | Watch | They do the job once, the way they do it today, on the first example. If nobody does it today, they do it the way the business wants it done. Time it, and write down each step as they talk. |
| 20–35 | Write the procedure | Turn the steps into a written procedure together. Agree who approves, what that person must check every time, and who keeps the short log. |
| 35–65 | Build | Put their procedure and settings into the starter workflow, the way described below. Run it on the first example and fix what fails, saying aloud what you are changing. |
| 65–80 | Test | Run it untouched on the second and third examples, each with its own day. Compare each with the result they brought. Time each run, review included. Note every failure. |
| 80–90 | Wrap up | Show how to run it, what must be in place before live work, and that a person sends or posts each draft from their own account. Say what it cannot do. They download the finished workflow file and send you a copy, once you have both checked that no customer's details are in it. Agree one next step. If it is the audit, ask "May I email you the details?" and note who said yes and when. |

**Getting their procedure into the workflow.** The starter file is already in the business's account, so the business's person changes it there:

1. They open a new chat, paste in the written procedure and ask Claude to put it, and the settings, into the starter skill.
2. The skill's file opens beside the chat. You both read the change. To correct a line, they highlight it, choose "Edit with Claude" and say what they want ([Anthropic's steps](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills), read on 29 December 2026).
3. They save it, start a new chat and run it on the first example. They end the sentence with "Treat today as [the day of the example]". Without that the workflow counts from today, and old quotes show as run out.

If that does not work on the day, put the procedure into your own copy of the starter `SKILL.md`, with no customer's details in it. Zip its folder and send it. They delete the first one and upload yours. Rehearse both ways in your own account before your first session, because nobody has tested either.

## If something that must stay out appears

For example a card number in an enquiry, a door code in a job note, or a customer's details that the written decision does not cover. In this order:

1. **Stop the screen share,** theirs or yours, and any recording.
2. **Say what you saw,** without reading it out: "That message shows a card number."
3. **Do not save it,** copy it or write it down.
4. **Close the chat or the file.** Carry on in a new chat, with a clean example or sample data.
5. **Tell the business in writing the same day:** what appeared, where, and what you both did. Leave the detail itself out.

The business and its adviser decide what happens to the old chat and who else must be told. Delete any recording that shows it, and the video service's copy too.

The full list is in the "what to bring" note. Tax returns, other ATO records and anything about a suspicious matter report stay out too.

## Within 24 hours

The terms promise two business days. Aim for one.

- [ ] Send the workflow file, a one-page summary, and the recording if they asked for one. Note the date to delete your copy and the video service's copy.
- [ ] Update the row in your pipeline sheet.
- [ ] Send the follow-up message. Offer the audit only if the session went well and they said yes to hearing about it.
- [ ] Ask for one line of feedback and one introduction.

The summary covers:

- What was built, how to run it, and what must be in place before live work: the written decision, the words in the privacy policy and beside the web form, and the blocks
- The reviewer's checklist, and an empty log for who checked what, and when
- Each failure seen and what was changed
- The timings, described exactly: one timing by hand while they talked you through it, and two timings with the workflow. Add this sentence: "One timing against two is not a measurement."

## When it goes wrong

- **The build is not working by minute 60.** Stop building. Finish the written procedure and the reviewer's checklist, which are useful without the workflow. Then let the business choose: you complete the workflow within 48 hours, or you refund the fee.
- **They ask "May we email these people?"** The business and its adviser decide that, so do not say yes. One enquiry or purchase is generally not a yes to marketing. The workflow counts only people with a record of saying yes.
- **They want it to send by itself.** Say: "Nothing I set up sends, posts, spends, changes a price or deletes without a person at your business approving."
- **The output is wrong and you cannot see why.** Say so. Do not explain it away or show a result you edited by hand.
- **The person who does the work is absent.** Reschedule. An owner describing someone else's job gives you the wrong procedure.

## The refund promise

Use one sentence everywhere, word for word:

> If the workflow has not run on at least one example by the end of the session, tell me within seven days and I will refund the $300.

Where you explain it in full, add "This is in addition to your rights under the Australian Consumer Law."

The promise is a suggestion. Keep it only if you will honour it. The business's legal rights apply either way, so never write "no refunds".

## The credit towards the audit

Use one sentence here too, word for word:

> If you go on to the audit, the $300 comes off its price.

Take it off the first half of the audit fee. Each audit takes one credit, each session fee counts once, and a fee you refunded does not count.

## Notes

- **Recording.** The promise is "I record only if you ask for it and everyone on the call has said yes." Ask again when someone joins late, and count an AI note-taker as a recording. Several states and territories need everyone's agreement to record a private conversation (read as a search excerpt on 29 December 2026).
- **Your first three sessions.** Run them with people who know you, and say they are among your first. Ask them where it dragged.
- **Good weeks to offer** are in [`outreach-messages.md`](outreach-messages.md).
