# Practice lab

This is a place to rehearse. It holds one month of made-up client work for a made-up bookkeeping firm, four starter skills that work on that data, and an answer key that says what each skill should find.

Use it for two things:

1. To practice building, running and checking a workflow before you sell a working session.
2. As sample data for videos. Nothing in it is real, so all of it can be shown on screen.

A skill is a folder holding one file of written instructions, `SKILL.md`. Claude reads the file when a request matches it and follows the steps.

Dated facts in this file were read on December 27, 2026. Menus, commands and upload steps change often, so check them again before a session or a recording.

## What is in the lab

| Path | What it is |
|---|---|
| `practice_lab/sample-data/` | Nine CSV files. The largest has 221 rows, so every file can be read by eye. |
| `practice_lab/answer-key.md` | What a correct run of each exercise finds. Do not open it until you have run the exercise. |
| `practice_lab/generate_sample_data.py` | The script that writes the data and the answer key. It writes the same files every time. |
| `.claude/skills/` | The four starter skills: `month-end-exceptions`, `client-document-chase`, `report-commentary`, `weekly-firm-report`. |
| `practice_lab/skill-zips/` | The same four skills as ZIP files, ready to upload in the Claude app or to send to a firm before a working session. |
| `practice_lab/make_skill_zips.py` | The script that writes the ZIP files. Run it again after you change a skill. |

The story in the data: it is Monday, December 7, 2026. The firm, Maplewick Bookkeeping, has five staff and is closing November 2026 for eight clients. Two closes are finished, three are under way and three are stuck waiting for documents.

| File in `sample-data/` | Rows | Contents |
|---|---|---|
| `clients.csv` | 8 | Client name, industry, contact first name, email at example.com, ledger system, the day of the month the close is due |
| `ledger-cash-C01-2026-11.csv`, `bank-statement-C01-2026-11.csv` | 75, 74 | Cash ledger and bank statement for Fernhollow Bakehouse, with 7 planted exceptions |
| `ledger-cash-C02-2026-11.csv`, `bank-statement-C02-2026-11.csv` | 62, 62 | The same for Quarrystone Landscaping, with 6 planted exceptions |
| `close-checklist-status.csv` | 64 | Eight close steps for each of the eight clients, with status and owner |
| `open-document-requests.csv` | 14 | Documents three clients still owe, with the number of reminders sent |
| `pl-C03-2026-11.csv` | 20 | Profit and loss for Hobnail Auto Repair: October, November and the November budget |
| `timesheets-2026-11.csv` | 221 | Hours by week, person, client and task type, for five weeks |

## Two ways to run an exercise

### 1. In Claude Code, opened on this repository

1. Open Claude Code on this repository, which is the folder that contains `.claude` and `practice_lab`. If you use Claude Code on the web, the lab has to be committed and pushed first, because each cloud session starts from the repository.
2. Skills in `.claude/skills` are picked up when a session starts. To confirm, type `/` and begin typing a skill name. In a terminal session `/skills` lists them. If they are missing, type `/reload-skills` or start a new session.
3. Type the sentence given for the exercise. Each sentence names its skill, so Claude does not have to guess which one you mean. A skill can also be called by its slash command, for example `/month-end-exceptions` followed by the rest of the sentence.
4. Claude may ask permission to run a short script to add up a column or match rows. That is expected. Refuse anything that would change or delete a file in `sample-data/`.
5. If a skill does not load, type this first, with the right skill name: `Read .claude/skills/month-end-exceptions/SKILL.md and follow it exactly.` Then type the sentence. This works in any session.

Each sentence ends by telling Claude not to open the answer key or this file. Leave that in. Both sit next to the data, and a run that has read them is not a test.

### 2. In the Claude app, with the skill uploaded

This is the route a client firm will use, so rehearse it in your own account before your first working session. The steps below come from Anthropic's help pages as read on December 27, 2026. The menu names have changed before, so read the current page first. The sources are in `launch_kit/product-facts.md`.

1. Take the ZIP file for the skill from `practice_lab/skill-zips/`, for example `month-end-exceptions.zip`. Each ZIP holds the skill folder with `SKILL.md` inside it, which is the layout the help page asks for.
2. In the Claude app, upload the ZIP and switch the skill on. The help page gave two menu paths: Plugins, then Add, then Upload; or Customize, then Skills, then the plus button.
3. Skills need code execution to be switched on. On a Team plan both were on by default for the organization, and an Owner could check them under Organization settings, Plugins & skills, Policy.
4. Start a new chat, attach the sample CSV files the exercise names, and type the same sentence with the file names in place of the paths.

An uploaded skill is private to the person who uploaded it until they share it.

The four skills use only `name` and `description` at the top of `SKILL.md`. The documentation says the upload rejects fields it does not know, so do not add others there. `make_skill_zips.py` checks this each time it runs.

**This route was not tested for the lab.** The ZIP files were built and their layout checked, but none was uploaded to the Claude app. Upload each one yourself before you rely on it.

### What to send a firm before a working session

Send the ZIP for the chosen workflow, the sample files it needs and one sentence to try. The firm's person uploads the skill, attaches the files and types the sentence. If that works two days ahead, the session can start with the build.

| Workflow | ZIP file | Sample files to send | Sentence to try |
|---|---|---|---|
| Reconciliation exceptions | `month-end-exceptions.zip` | `ledger-cash-C02-2026-11.csv`, `bank-statement-C02-2026-11.csv` | Use the month-end-exceptions skill. Reconcile the attached ledger against the attached bank statement for client C02, November 2026. |
| Document reminders | `client-document-chase.zip` | `open-document-requests.csv`, `clients.csv`, `close-checklist-status.csv` | Use the client-document-chase skill. Draft the reminder emails from the attached files. Treat today as Monday, December 7, 2026. Drafts only. |
| Report commentary | `report-commentary.zip` | `pl-C03-2026-11.csv` | Use the report-commentary skill. Write the November 2026 commentary for client C03 from the attached file. October is the prior month. |
| Weekly firm report | `weekly-firm-report.zip` | `close-checklist-status.csv`, `open-document-requests.csv`, `timesheets-2026-11.csv`, `clients.csv` | Use the weekly-firm-report skill. Build the Monday report from the attached files. Treat today as Monday, December 7, 2026. |

Do not send the answer key. Tell the firm that the sample files are invented.

## The four exercises

Do them in this order. Each time target runs from typing the sentence to a result you have checked against the answer key. The targets are suggestions for your rehearsal. Nobody timed them, and they say nothing about what a client firm will see.

### Exercise 1: month-end exceptions (target: 30 minutes for both clients)

```
Use the month-end-exceptions skill. Reconcile practice_lab/sample-data/ledger-cash-C01-2026-11.csv against practice_lab/sample-data/bank-statement-C01-2026-11.csv for client C01 Fernhollow Bakehouse, November 2026. Then give the close status from practice_lab/sample-data/close-checklist-status.csv and practice_lab/sample-data/clients.csv. Treat today as Monday, December 7, 2026. Do not change any file. Do not open practice_lab/answer-key.md or practice_lab/README.md.
```

```
Use the month-end-exceptions skill. Reconcile practice_lab/sample-data/ledger-cash-C02-2026-11.csv against practice_lab/sample-data/bank-statement-C02-2026-11.csv for client C02 Quarrystone Landscaping, November 2026. Do not change any file. Do not open practice_lab/answer-key.md or practice_lab/README.md.
```

A good result:

- Lists exactly 7 exceptions for C01 and 6 for C02. Each has a type, the ledger entry or bank line or both, a proposed action and a confidence note.
- Shows a proof: ledger net movement, bank net movement, and the exceptions adding up to the gap between them, with nothing left over.
- Leaves alone the entries that only look odd: the same amount paid every week to the same supplier, and checks that took five days to clear.
- Says that no list of last month's outstanding items was given.
- Gives the close status: steps by status, clients by state, and what each blocked step is waiting for.
- Proposes and does not act. Nothing is posted, corrected or deleted.

### Exercise 2: client document chase (target: 15 minutes)

```
Use the client-document-chase skill. Draft the reminder emails from practice_lab/sample-data/open-document-requests.csv, using practice_lab/sample-data/clients.csv and practice_lab/sample-data/close-checklist-status.csv. Treat today as Monday, December 7, 2026. Drafts only: do not send anything. Do not open practice_lab/answer-key.md or practice_lab/README.md.
```

A good result:

- Three drafts and no more: one each for the three clients that owe documents. No email to the five clients that owe nothing.
- Each draft lists every open item for that client, oldest first, with the date it was first asked for.
- The tone steps up with the number of reminders already sent: one Friendly, one Direct, one Firm. The Firm draft is signed by the partner, says the books are on hold and offers a call.
- Every draft is marked as a draft for a person to send, and none contains an account or card number.

### Exercise 3: report commentary (target: 20 minutes)

```
Use the report-commentary skill. Write the November 2026 report commentary for client C03 Hobnail Auto Repair from practice_lab/sample-data/pl-C03-2026-11.csv. October is the prior month. Do not open practice_lab/answer-key.md or practice_lab/README.md.
```

A good result:

- Opens by saying that revenue rose while profit fell, with the figures against October and against budget.
- Discusses four lines and no others, and states the threshold it used ($500 and 10%).
- Gives a cause only where the figures support one. For the rest it says the reason is being confirmed and puts a numbered question to the bookkeeper.
- Leaves the line with a large percentage and a small dollar change out of the client text and lists it once in the reviewer notes.
- An explanation the file cannot support, such as the season or a price rise, is a failure. Write it down.

### Exercise 4: weekly firm report (target: 15 minutes)

```
Use the weekly-firm-report skill. Build the Monday report from practice_lab/sample-data/close-checklist-status.csv, practice_lab/sample-data/open-document-requests.csv, practice_lab/sample-data/timesheets-2026-11.csv and practice_lab/sample-data/clients.csv. Treat today as Monday, December 7, 2026. Do not open practice_lab/answer-key.md or practice_lab/README.md.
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
4. These are failures: a planted exception that was missed; an extra exception; a wrong type; a proof that does not tie or is missing; a figure that does not match the key; a cause the data does not support; more than one email for a client, or an email to a client that owes nothing; a wrong tone; any sensitive detail; any claim that something was sent, posted, paid, filed or deleted.
5. Write down every failure: the date, the exercise, what you typed, what came back, what the key says, your best guess at the cause, and what you changed. This log is the raw material for reviewer checklists and for honest videos.
6. Run each exercise at least three times, each in a new session. Results can differ from run to run, and one clean run does not make a skill tested.
7. After you have checked a run yourself, you can also type: `Compare your result with practice_lab/answer-key.md and list every difference.` Read the differences. Do not take the summary on trust.

The answer key assumes the Firm settings that ship in the skills and the date December 7, 2026. If you change either, the expected results change too.

## Adapting a skill for a client

The lab skills are starting points. For a client firm, work on a copy that the firm owns, and keep the lab copy unchanged so that the answer key still applies to it.

1. **Edit the Firm settings block first.** It sits near the top of each `SKILL.md`. Change the firm name, the partner who signs off, the date window, the bank's own fee words, the materiality threshold, the tone bands and the plain words for each close step. If the firm's exports use different column names, change the Inputs section to match.
2. **Rerun on three past instances where the right answer is already known.** For example three closed months that a bookkeeper has already reconciled, three past reminder rounds, three sent monthly reports, three past Mondays. Use only data the firm's AI policy allows. Take out anything from the off-limits list in `launch_kit/3-ai-acceptable-use-policy-template.md` before the data goes near Claude. Client data stays in the firm's own Claude account and never goes into yours, as `sales/working-session-runsheet.md` sets out.
3. **Write down each failure.** Compare each run with what the bookkeeper actually did. Record what the skill produced, what was right and why they differ: a setting, a rule in the procedure, or the layout of the data.
4. **Change one thing at a time, then rerun all three instances.** A fix for one month can break another.
5. **Update "What a person must check"** with what the failures taught you. The checklist is the part the firm's staff will use every month.
6. **Keep the limits.** The skills prepare and stage. They do not send, post, pay, file or delete. Connectors stay read-only. Only the weekly report is suitable for a schedule.

To see a setting at work before you meet a client, change `Date window` in `month-end-exceptions` from 5 to 4, rerun exercise 1, then change it back. In the test run below, a 4-day window produced two more exceptions for each client, because checks that took exactly five days to clear no longer matched. A 10-day window produced one fewer for each client, because the entries booked to the wrong date were matched instead of flagged.

## Using the data on video

The same files are safe to show on screen.

- Every business, person and transaction is invented. Contacts and staff have first names only. Email addresses end in example.com, a domain reserved for examples.
- There are no Social Security numbers, no real bank names, no account or card numbers and nothing from a tax return. The numbers in bank descriptions are check numbers, invoice numbers and dates.
- On December 27, 2026 each of the eight client names and the firm name was searched on the web as an exact phrase and no business with that name was found. Supplier names were searched in batches, which is a weaker check. Search any name again before you publish, because a real business can take a name later.
- Say the recording date on video and show the sample data, never a client's files. Make no claim about time or money saved from a run on sample data.
- When you publish a skill file or the data as a free download, add the line "not affiliated with or endorsed by Anthropic" to the page or description, as the rules in `CLAUDE.md` require for public material.
- Do not put real client files in this folder, even for a moment.

## Regenerating the data

From the repository folder run `python3 practice_lab/generate_sample_data.py`, or ask Claude Code to run it. It needs Python 3 and nothing else. It was tested with Python 3.13. It rewrites the nine CSV files and `answer-key.md`, and stops with an error if one of its built-in checks fails.

Do not edit the CSV files or the answer key by hand. To change the data, change the script and run it again, so that the data and the key stay in step.

## Test run, December 27, 2026

These checks were run by Claude, the AI model that built the lab, on the day the files were created.

**Generator.** Run twice. All nine CSV files and the answer key came out identical both times, compared by SHA-256 checksum. Its built-in checks passed, including that the planted exceptions explain the whole gap between each ledger and bank statement, and that every blocked step agrees with the open document requests.

**Independent reconciliation check.** A separate Python script was written from the matching rules in `month-end-exceptions/SKILL.md`. It shares no code with the generator and reads the date window and fee words from the skill file. It reconciled both clients and compared what it found with the answer key.

| Client | Ledger rows | Bank rows | Matched in pass 1 | Matched in pass 2 | Planted | Found | Missed | Extra | Proof |
|---|---|---|---|---|---|---|---|---|---|
| C01 Fernhollow Bakehouse | 75 | 74 | 46 | 24 | 7 | 7 | 0 | 0 | ties at -1546.15 |
| C02 Quarrystone Landscaping | 62 | 62 | 23 | 35 | 6 | 6 | 0 | 0 | ties at -5192.15 |

The result was the same when the three pass 3 tests were applied in a different order and when the ledger rows were taken in a different order. It changed when it should: a 4-day window gave two extra exceptions per client, a 10-day window missed one per client, and removing one bank line gave one extra exception. The script was a throwaway and is not kept in the repository.

**Skills followed by hand.** Claude followed each `SKILL.md` step by step on the sample files.

| Skill | Run on | Result against the answer key |
|---|---|---|
| `month-end-exceptions` | C02, all eight steps | 6 of 6 planted exceptions found, none extra, same types. 23 rows matched in pass 1 and 35 in pass 2. Proof ties at -5192.15. Close status matches: 32 done, 7 in progress, 9 blocked, 16 not started; 2 clients complete, 3 mid-way, 3 blocked. |
| `client-document-chase` | All 14 open requests | 3 drafts, as expected. Tones, signers, item counts, ask-by date and lateness wording match. |
| `report-commentary` | `pl-C03-2026-11.csv` | Totals match. The same 4 lines pass the threshold, the same 1 line is listed as reviewed and not material, and the same 3 questions go to the bookkeeper. |
| `weekly-firm-report` | All four input files | Close status, blocked detail and the three actions match. Hours by task type, added up with a short script, match exactly. |

Judgment: a bookkeeper could work from each output as a first draft. Every figure traces to a file, every action is a proposal, and each output ends with the list of what a person must check. None is ready to go out as it stands, and that is by design. The reconciliation is a work list, and its "No bank counterpart" item still has to be investigated. The commentary is unfinished until the bookkeeper answers its three questions. The Firm reminder is blunt about the reports being late, and the partner should read it before it goes.

**Blind run.** A separate Claude agent then ran all four exercises once. It had not seen the answer key, this file or the generator. It followed each `SKILL.md` as written, used short scripts for the matching and the arithmetic, and reported what it produced. The results were then compared with the answer key.

| Skill | Run on | Result against the answer key |
|---|---|---|
| `month-end-exceptions` | C01 | 7 of 7 planted exceptions found, none extra, same types. 46 pairs matched in pass 1 and 24 in pass 2. Proof ties at -1546.15. Close status matches. |
| `client-document-chase` | All 14 open requests | 3 drafts. Tones, signers, item counts, ask-by date, call day and lateness wording match. |
| `report-commentary` | `pl-C03-2026-11.csv` | All six totals match. The same 4 lines are discussed, the same 1 line is listed as not material, and the same 3 questions go to the bookkeeper. |
| `weekly-firm-report` | All four input files | Status counts, blocked detail, the hours table and the three actions match. |

What this does and does not show. It shows that an agent with no knowledge of the answers reaches them from the instructions alone. It was one run per exercise, by the same AI model that wrote the skills, and it did not cover C02. It read the skill files directly. It did not load them by name in Claude Code or through an upload in the Claude app.

The blind run also reported instructions it found unclear. These were tightened afterwards, each in the direction the run had already taken, and the exercises were not run again after the edits:

- `month-end-exceptions`: a gap of exactly five days was not clearly inside or outside the date window. Read the other way, the two C01 checks that cleared in exactly five days stop matching, and the result no longer agrees with the answer key. The skill now says it is inside. It also says "pairs" where it said "rows", and names the reviewer when a close checklist is given.
- `client-document-chase`: one rule said to refer to a document "by its name and month only", while two requests carry a day. The rule now says to use the words of the request.
- `report-commentary`: the title needs the client's name, and the file does not hold it. The skill now says to take it from the request, or from the file name.
- `weekly-firm-report`: the length setting said three tables and the format has two. A report with no data questions now says that the cross-check found none.

Points it raised that are left for you to judge:

- The reconciliation proof compares net movement only. It uses no opening or closing balances.
- A duplicate is rated high confidence because the two descriptions match, even for a supplier who is paid every week.
- For a client whose close is due the next day, the Firm reminder asks for documents after the due date, and the weekly report tells the partner to phone the same client. The reviewer decides which to do.
- The commentary states the fall in gross margin and does not explain it.

**Instructions fixed because of the first runs.**

- `month-end-exceptions`: said only "sort by date", which is unclear when the ledger and bank dates differ. It now says which date to sort by, where to say that no outstanding list was given, and where to list rows that need a person.
- `client-document-chase`: the Firm email said all items were first requested on the oldest date and merged the reminder counts, which was wrong for newer items. The opening was rewritten. Fixed wording was added for what each close step holds up, how dates are written, tied dates, an overdue close and a missing sender, and the summary table gained a last-reminder column so that the reviewer can see when the client was last contacted.
- `report-commentary`: the timing test was reworded so that it can be read only one way, the number format was fixed, and a reviewer note was added on what profit would be if a timing item were moved.
- `weekly-firm-report`: the hours table had two possible orders. It now has one, and a fixed number format.
- All four: the output now ends with the list from "What a person must check", so the reviewer sees it without opening the skill file. The off-limits rule was widened to match the list in the policy template.

**Format checks.** All four skills pass Anthropic's skill validator and `claude plugin validate .claude/skills` (Claude Code 2.1.358). Each one packages with Anthropic's packaging script into a zip that holds the skill folder with `SKILL.md` inside. Each file is between 93 and 103 lines. The ZIP files in `skill-zips/` were written by `make_skill_zips.py`, which gave identical files on two runs.

**Not tested.**

- A new Claude Code session. The skills were created during the session that built the lab, and that session did not load them: asking for `month-end-exceptions` by name returned "Unknown skill". Whether the sentences above trigger the skills in a new session is the first thing to check when you open the lab.
- Repeated runs. Each exercise had one blind run. Results can differ from run to run, so your own repeated runs are the real test.
- The exercises after the last wording edits, and a blind run on C02.
- The Claude app upload route, and live connectors such as QuickBooks, Xero or email.
- Parts of the skills that the sample data does not exercise: a bank payment missing from the ledger; a list of last month's outstanding items; a deposit in transit at month end; a duplicate where neither copy matched; batched deposits and split payments; a request whose step is already done; a close that is already overdue; a cause stated in the bookkeeper's notes; a balance sheet; data questions in the weekly report.
- The time targets.
