# Practice lab

This is a place to rehearse. It holds one month of made-up client work for a made-up Australian bookkeeping firm, four starter skills that work on that data, and an answer key that says what each skill should find.

Use it for two things:

1. To practise building, running and checking a workflow before you sell a working session.
2. As sample data for videos. Nothing in it is real, so all of it can be shown on screen.

A skill is a folder holding one file of written instructions, `SKILL.md`. Claude reads the file when a request matches it and follows the steps.

The commands in this file were read on 27 December 2026, and the upload steps on 29 December 2026. They change often, so check them again before a session or a recording.

## What is in the lab

| Path | What it is |
|---|---|
| `practice_lab/sample-data/` | Nine CSV files. The largest has 212 rows, so every file can be read by eye. |
| `practice_lab/answer-key.md` | What a correct run of each exercise finds. Do not open it until you have run the exercise. |
| `practice_lab/generate_sample_data.py` | The script that writes the data and the answer key. It writes the same files every time. |
| `.claude/skills/` | The four starter skills: `month-end-exceptions`, `client-document-chase`, `report-commentary`, `weekly-firm-report`. |
| `practice_lab/skill-zips/` | The same four skills as ZIP files, ready to upload in the Claude app or to send to a firm before a working session. |
| `practice_lab/make_skill_zips.py` | The script that writes the ZIP files. Run it again after you change a skill. |

The story in the data: it is Monday 7 December 2026. The firm, Maplewick Bookkeeping, has five staff. The files cover eight of its clients, for November 2026. Two closes are finished, three are under way and three are stuck waiting for documents.

| File in `sample-data/` | Rows | Contents |
|---|---|---|
| `clients.csv` | 8 | Client name, industry, contact first name, email at example.com, ledger system, the day of the month the close is due |
| `ledger-cash-C01-2026-11.csv`, `bank-statement-C01-2026-11.csv` | 82, 81 | Cash ledger and bank statement for Fernhollow Bakehouse, with 7 planted exceptions |
| `ledger-cash-C02-2026-11.csv`, `bank-statement-C02-2026-11.csv` | 66, 66 | The same for Quarrystone Landscaping, with 6 planted exceptions |
| `close-checklist-status.csv` | 64 | Eight close steps for each of the eight clients, with status and owner |
| `open-document-requests.csv` | 14 | Documents three clients still owe, with the number of reminders sent |
| `pl-C03-2026-11.csv` | 21 | Profit and loss for Hobnail Auto Repairs: October, November and the November budget |
| `timesheets-2026-11.csv` | 212 | Hours by week, person, client and task type, for five weeks |

## Two ways to run an exercise

### 1. In Claude Code, opened on this repository

1. Open Claude Code on this repository, which is the folder that contains `.claude` and `practice_lab`. If you use Claude Code on the web, the lab has to be committed and pushed first, because each cloud session starts from the repository.
2. Skills in `.claude/skills` are picked up when a session starts. To confirm, type `/` and begin typing a skill name. In a terminal session `/skills` lists them. If they are missing, type `/reload-skills` or start a new session.
3. Type the sentence given for the exercise. Each sentence names its skill, so Claude does not have to guess which one you mean. A skill can also be called by its slash command, for example `/month-end-exceptions` followed by the rest of the sentence.
4. Claude may ask permission to run a short script to add up a column or match rows. That is expected. Refuse anything that would change or delete a file in `sample-data/`.
5. If a skill does not load, type this first, with the right skill name: `Read .claude/skills/month-end-exceptions/SKILL.md and follow it exactly.` Then type the sentence. This works in any session.

Each sentence ends by telling Claude not to open the answer key or this file. Leave that in. Both sit next to the data, and a run that has read them is not a test.

### 2. In the Claude app, with the skill uploaded

This is the route a client firm will use, so rehearse it in your own account before your first working session. The steps below come from Anthropic's help pages as read on 29 December 2026. The menu names have changed before, so read the current page first. The sources are in `launch_kit/product-facts.md`.

1. Take the ZIP file for the skill from `practice_lab/skill-zips/`, for example `month-end-exceptions.zip`. Each ZIP holds the skill folder with `SKILL.md` inside it, which is the layout the help page asks for.
2. In the Claude app, upload the ZIP and switch the skill on. The help page gives two menu paths: Plugins, "Add", "Upload plugin"; or, if you still see Customize in the sidebar, Customize, Skills, the plus button, "Create skill", "Upload a skill".
3. Skills need code execution to be switched on. On a Team plan skills are on by default for the organisation. An Owner can check both under Organization settings, Plugins & skills, Policy.
4. Start a new chat, attach the sample CSV files the exercise names, and type the same sentence with the file names in place of the paths.

An uploaded skill is private to the person who uploaded it until they share it.

The four skills use only `name` and `description` at the top of `SKILL.md`. The documentation says the upload rejects fields it does not know, so do not add others there. `make_skill_zips.py` checks this each time it runs.

**This route was not tested for the lab.** The ZIP files were built and their layout checked, but none was uploaded to the Claude app. Upload each one yourself before you rely on it.

### What to send a firm before a working session

Send the ZIP for the chosen workflow, the sample files it needs and one sentence to try. The firm's person uploads the skill, attaches the files and types the sentence. If that works two days ahead, no session time goes on fixing the upload.

| Workflow | ZIP file | Sample files to send | Sentence to try |
|---|---|---|---|
| Reconciliation exceptions | `month-end-exceptions.zip` | `ledger-cash-C02-2026-11.csv`, `bank-statement-C02-2026-11.csv` | Use the month-end-exceptions skill. Reconcile the attached ledger against the attached bank statement for client C02, November 2026. |
| Document reminders | `client-document-chase.zip` | `open-document-requests.csv`, `clients.csv`, `close-checklist-status.csv` | Use the client-document-chase skill. Draft the reminder emails from the attached files. Treat today as Monday 7 December 2026. Drafts only. |
| Report commentary | `report-commentary.zip` | `pl-C03-2026-11.csv` | Use the report-commentary skill. Write the November 2026 commentary for client C03 from the attached file. October is the prior month. |
| Weekly firm report | `weekly-firm-report.zip` | `close-checklist-status.csv`, `open-document-requests.csv`, `timesheets-2026-11.csv`, `clients.csv` | Use the weekly-firm-report skill. Build the Monday report from the attached files. Treat today as Monday 7 December 2026. |

Do not send the answer key. Tell the firm that the sample files are invented.

## The four exercises

Do them in this order. Each time target runs from typing the sentence to a result you have checked against the answer key. The targets are suggestions for your rehearsal. Nobody timed them, and they say nothing about what a client firm will see.

### Exercise 1: month-end exceptions (target: 30 minutes for both clients)

```
Use the month-end-exceptions skill. Reconcile practice_lab/sample-data/ledger-cash-C01-2026-11.csv against practice_lab/sample-data/bank-statement-C01-2026-11.csv for client C01 Fernhollow Bakehouse, November 2026. Then give the close status from practice_lab/sample-data/close-checklist-status.csv and practice_lab/sample-data/clients.csv. Treat today as Monday 7 December 2026. Do not change any file. Do not open practice_lab/answer-key.md or practice_lab/README.md.
```

```
Use the month-end-exceptions skill. Reconcile practice_lab/sample-data/ledger-cash-C02-2026-11.csv against practice_lab/sample-data/bank-statement-C02-2026-11.csv for client C02 Quarrystone Landscaping, November 2026. Do not change any file. Do not open practice_lab/answer-key.md or practice_lab/README.md.
```

A good result:

- Lists exactly 7 exceptions for C01 and 6 for C02. Each has a type, the ledger entry or bank line or both, a proposed action and a confidence note.
- Shows a proof: ledger net movement, bank net movement, and the exceptions adding up to the gap between them, with nothing left over.
- Leaves alone the entries that only look odd: the same amount paid every week to the same supplier, and payments that took exactly five days to clear.
- Says that no list of last month's outstanding items was given.
- Gives the close status: steps by status, clients by state, and what each blocked step is waiting for.
- Proposes and does not act. Nothing is posted, corrected or deleted.

### Exercise 2: client document chase (target: 15 minutes)

```
Use the client-document-chase skill. Draft the reminder emails from practice_lab/sample-data/open-document-requests.csv, using practice_lab/sample-data/clients.csv and practice_lab/sample-data/close-checklist-status.csv. Treat today as Monday 7 December 2026. Drafts only: do not send anything. Do not open practice_lab/answer-key.md or practice_lab/README.md.
```

A good result:

- Three drafts and no more: one each for the three clients that owe documents. No email to the five clients that owe nothing.
- Each draft lists every open item for that client, oldest first, with the date it was first asked for.
- The tone steps up with the number of reminders already sent: one Friendly, one Direct, one Firm. The Firm draft is signed by the partner, says the books are on hold and offers a call.
- Every draft is marked as a draft for a person to send, and none contains an account or card number.

### Exercise 3: report commentary (target: 20 minutes)

```
Use the report-commentary skill. Write the November 2026 report commentary for client C03 Hobnail Auto Repairs from practice_lab/sample-data/pl-C03-2026-11.csv. October is the prior month. Do not open practice_lab/answer-key.md or practice_lab/README.md.
```

A good result:

- Opens by saying that revenue rose while profit fell, with the figures against October and against budget.
- Discusses four lines and no others, and states the threshold it used ($500 and 10%).
- Gives a cause only where the figures support one. For the rest it says the reason is being confirmed and puts a numbered question to the bookkeeper.
- Leaves the line with a large percentage and a small dollar change out of the client text and lists it once in the reviewer notes.
- An explanation the file cannot support, such as the season or a price rise, is a failure. Write it down.

### Exercise 4: weekly firm report (target: 15 minutes)

```
Use the weekly-firm-report skill. Build the Monday report from practice_lab/sample-data/close-checklist-status.csv, practice_lab/sample-data/open-document-requests.csv, practice_lab/sample-data/timesheets-2026-11.csv and practice_lab/sample-data/clients.csv. Treat today as Monday 7 December 2026. Do not open practice_lab/answer-key.md or practice_lab/README.md.
```

A good result:

- Fits on one page: what is done, what is blocked and by what, where the hours went, three things to act on.
- Names the two finished clients and gives 32 of 64 steps done.
- Shows reconciliation and document chasing as the two largest uses of time, in the latest week and across all five weeks, with hours that add up to the totals in the answer key.
- Gives three actions in order of the nearest due date, each with a named person.
- Reports hours by task type and client. It does not rank or judge individual staff.

## Checking a result against the answer key

1. Finish the run first. Then open `practice_lab/answer-key.md`.
2. Compare the counts, then go through the items one by one. For exercise 1, tick each planted exception in the key against a row in the result, and check that the result has no rows left over.
3. These can differ without being wrong: wording, the order of rows, how a date is written, the confidence notes.
4. These are failures: a planted exception that was missed; an extra exception; a wrong type; a proof that does not tie or is missing; a figure that does not match the key; a cause the data does not support; more than one email for a client, or an email to a client that owes nothing; a wrong tone; any sensitive detail; any claim that something was sent, posted, paid, lodged or deleted.
5. Write down every failure: the date, the exercise, what you typed, what came back, what the key says, your best guess at the cause, and what you changed. This log is the raw material for reviewer checklists and for honest videos.
6. Run each exercise at least three times, each in a new session. Results can differ from run to run, and one clean run does not make a skill tested.
7. After you have checked a run yourself, you can also type: `Compare your result with practice_lab/answer-key.md and list every difference.` Read the differences. Do not take the summary on trust.

The answer key assumes the Firm settings that ship in the skills and the date Monday 7 December 2026. If you change either, the expected results change too.

## Adapting a skill for a client

The lab skills are starting points. For a client firm, work on a copy that the firm owns, and keep the lab copy unchanged so that the answer key still applies to it.

1. **Edit the Firm settings block first.** It sits near the top of each `SKILL.md`. Change the firm name, the partner who signs off, the date window, the words the client's bank uses for its fees, for interest and for returned payments, the materiality threshold, the tone bands and the plain words for each close step. A tax or GST rule goes in only if the firm's registered agent has written it down. If the firm's exports use different column names, change the Inputs section to match.
2. **Rerun on three past instances where the right answer is already known.** For example three closed months that a bookkeeper has already reconciled, three past reminder rounds, three sent monthly reports, three past Mondays. Use a client's records only after that client has agreed, or records that nobody could link to a client. Take out everything on the "What to leave out" list in `sales/working-session-what-to-bring.md` before the data goes near Claude. Client data stays in the firm's own Claude account and never goes into yours, as `sales/working-session-runsheet.md` sets out.
3. **Write down each failure.** Compare each run with what the bookkeeper actually did. Record what the skill produced, what was right and why they differ: a setting, a rule in the procedure, or the layout of the data.
4. **Change one thing at a time, then rerun all three instances.** A fix for one month can break another.
5. **Update "What a person must check"** with what the failures taught you. The checklist is the part the firm's staff will use every month. Keep its last line, for the client's file: which tool was used, what for and who checked it.
6. **Keep the limits.** The skills prepare and stage. They do not send, post, pay, lodge or delete. Connectors stay read-only. Only the weekly report is suitable for a schedule.

To see a setting at work before you meet a client, change `Date window` in `month-end-exceptions` from 5 to 4, rerun exercise 1, then change it back. In the test run below, a 4-day window produced two more exceptions for C01 and one more for C02, because electronic payments that took exactly five days to clear no longer matched. A 10-day window produced one fewer for each client, because the entries booked to the wrong date were matched instead of flagged.

## Using the data on video

The same files are safe to show on screen.

- Every business, person and transaction is invented. Contacts and staff have first names only. Email addresses end in example.com, a domain reserved for examples.
- There are no tax file numbers, no real bank names, no account or card numbers and nothing from a tax return. The numbers in bank descriptions are cheque numbers, invoice numbers and dates.
- On 27 December 2026 the firm's name and the client names were searched on the web as exact phrases, and no business with one of those names was found. Supplier names were searched in batches, which is a weaker check. Seven names changed slightly on 29 December 2026. Two of them, Pipewort Plumbing and Gas and Hollowbrook Energy, were searched again, and no business with either name was found. The other five were not: Hobnail Auto Repairs, Cobblewick Stone Supplies, Ironkettle Appliance Repairs, Puddlejump Irrigation Supplies and Pullcord Small Engine Repairs. Search any name again, and look it up on ASIC's business names register, before you show it in public, because a real business can take a name later.
- The tax, wage and super entries are there so that the ledger looks like an Australian one. They are invented amounts, not worked examples of any rule. Do not teach from them.
- Say the recording date on video and show the sample data, never a client's files. Make no claim about time or money saved from a run on sample data.
- When you publish a skill file or the data as a free download, add the line "not affiliated with or endorsed by Anthropic" to the page or description, as the rules in `CLAUDE.md` require for public material.
- Do not put real client files in this folder, even for a moment.

## Regenerating the data

From the repository folder run `python3 practice_lab/generate_sample_data.py`, or ask Claude Code to run it. It needs Python 3 and nothing else. It was tested with Python 3.13. It rewrites the nine CSV files and `answer-key.md`, and stops with an error if one of its built-in checks fails.

Do not edit the CSV files or the answer key by hand. To change the data, change the script and run it again, so that the data and the key stay in step.

## What the sample data leaves out

A bookkeeper who looks closely will notice these. They are limits of the lab, not mistakes to fix during a demonstration.

- The two ledgers and bank statements show movements only. There is no opening or closing balance, so the proof shows that the differences are explained, not that the account agrees with the bank's closing balance.
- Transfers from customers show a reference and no payer's name. A real statement usually shows one.
- There is one bank account for each client, one currency, and no GST code on any entry.
- Both ledgers belong to clients on Xero, where a bank feed has usually matched most lines already. In a demonstration, go straight to the exceptions list. Do not present the matching as the gain.
- Twelve of the 53 electronic transfers that match take two to five days to clear, which gives the date window something to do. Most real transfers between Australian banks arrive the same day or the next.
- The timesheets hold hours on these eight clients only, so a person's week looks short. They were also written separately from the checklist, so a payroll step can be done with no payroll hours beside it.
- All superannuation in the C03 profit and loss sits in overheads. Some firms put the part for workshop staff in cost of sales.
- The due date for the September quarter BAS assumes the later date that a client can have through a registered agent.

**Limits of the month-end skill.** It matches by amount and date and does not compare names, so two payments of the same amount to two different people can be paired. That is why its checklist asks a person to look through the pairs. A cheque that the ledger records by a number alone is recognised only after its word or number pattern is added to the "Cheque words" setting.

## Test run, 29 December 2026

These checks were run by Claude, the AI model that built the lab, on the day the Australian version of the data was made. The first version of the lab had American data and had its own tests on 27 December 2026. They do not apply to these files.

**The two scripts.** The generator and the script that writes the ZIP files were each run three times. All nine CSV files, the answer key and the four ZIP files came out identical each time, compared by SHA-256 checksum. The generator's built-in checks passed, including that the planted exceptions explain the whole gap between each ledger and bank statement, and that every blocked step agrees with the open document requests.

**Independent reconciliation check.** A separate Python script was written from the matching rules in `month-end-exceptions/SKILL.md`. It shares no code with the generator. It reconciled both clients, and its result was compared with the answer key.

| Client | Ledger rows | Bank rows | Matched in pass 1 | Matched in pass 2 | Planted | Found | Missed | Extra | Proof |
|---|---|---|---|---|---|---|---|---|---|
| C01 Fernhollow Bakehouse | 82 | 81 | 51 | 26 | 7 | 7 | 0 | 0 | ties at -1546.15 |
| C02 Quarrystone Landscaping | 66 | 66 | 25 | 37 | 6 | 6 | 0 | 0 | ties at -5192.15 |

The result was the same when the ledger rows were taken in the opposite order. It changed when it should: a 4-day window gave two extra exceptions for C01 and one for C02, and a 10-day window gave one fewer for each. The script was a throwaway and is not kept in the repository.

**Runs by fresh Claude agents.** Each exercise was given to a separate Claude agent that had never seen the answer key. The agent had the skill, the sample files and the sentence, in a folder with nothing else in it. Another agent then compared each result with the key, figure by figure. These are the results for the skill files as they are now, one run each.

| Exercise | What the key says | What the run found |
|---|---|---|
| 1. Exceptions, C01 | 51 and 26 pairs, 7 exceptions, a gap of -1,546.15 | The same, with no exception missed and none added. The close status agrees too: 32 of 64 steps done, 2 clients complete, 3 mid-way, 3 blocked |
| 1. Exceptions, C02 | 25 and 37 pairs, 6 exceptions, a gap of -5,192.15 | The same, with none missed and none added |
| 2. Document chase | 3 drafts, 14 items, one Friendly, one Direct, one Firm | 3 drafts and none for the other five clients, all 14 items oldest first, the right tone and signer on each. Only the Firm draft offers a call |
| 3. Commentary | 18 totals, 4 lines to discuss, 3 questions | All of them, and no other line. The client text has 218 words, under the limit of 250 |
| 4. Weekly report | 32 of 64 steps done, 18.75 and 77.50 hours, 3 actions | All of them. The report has 380 words, a little over the "about 350" in its settings |

One run each shows that the skills can do this work. It does not show how often they fail, so run each exercise several times yourself.

**What the earlier runs changed.** Over several rounds that day the month-end skill was also run on changed copies of the data: a cheque that had been outstanding for months, a returned payment, bank interest, an entry reversed in the same month, a list of last month's outstanding items, rent paid at both ends of the month, and card takings that were mistyped. The runs on the lab's own data agreed with the key in every round. The changed copies showed places where the instructions could mislead, and the file was corrected after each round. In the last round it was run once more on a changed copy, and found all 13 exceptions in it.

**Format checks.** All four skills pass Anthropic's skill validator and `claude plugin validate .claude/skills` (Claude Code 2.1.358), and each one packages with Anthropic's packaging script. Each file is between 93 and 128 lines.

**Not tested.**

- A new Claude Code session. Every run read the skill file directly. Whether the sentences above load the skills by name in a new session is the first thing to check when you open the lab.
- The Claude app upload route, and live connections such as Xero, MYOB or email.
- Parts of the skills that no run has exercised: a deposit in transit at month end; a duplicate where neither copy matched; batched deposits and split payments; a request whose step is already done; a close that is already overdue; a cause stated in the bookkeeper's notes; a balance sheet; data questions in the weekly report.
- The time targets.
- The judgement of an Australian bookkeeper. No bookkeeper, accountant or BAS agent has looked at the data, the skills or the outputs. Ask one before you rely on them with a client.
