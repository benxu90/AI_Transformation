# Video 2 outline: chasing clients for documents

**Working title:** Chasing clients for documents: Claude drafts every reminder, your team approves
**Format:** Tutorial, 10 to 12 minutes
**Viewer:** Bookkeepers, client-service staff and practice managers in an Australian bookkeeping or accounting firm
**Free file:** `client-document-chase.zip` from [`practice_lab/skill-zips/`](../practice_lab/skill-zips/), with the three sample files it reads
**Call to action:** Download the skill file

This video shows a starter skill that already exists. A second Claude agent ran it on the practice-lab data and matched the answer key, in one run on 29 December 2026. You record it on the same data, so every firm and client on screen is made up.

The opening and the close are written out. The middle is in beats.

## Before you record

- [ ] Do practice exercise 2 at least three times, each in a new session, and check each run against the answer key. Write down every failure. You will describe them in the video.
- [ ] Upload the ZIP file in your own Claude account and run it there on the sample files. That is the route your viewers will use, and it was not tested when the lab was built.
- [ ] Read the current upload steps at the source and note the date. The sources are in `launch_kit/product-facts.md`.
- [ ] Search the invented firm and client names again, on the web and in ASIC's business names register, in case a real business has taken one.
- [ ] Put the ZIP file and the sample files somewhere you can link to, behind a link that counts clicks.

## Set up

- Your own Claude account, with the skill uploaded and switched on, and no client material in it.
- The three sample files ready to attach: `open-document-requests.csv`, `clients.csv` and `close-checklist-status.csv`.
- The skill file `SKILL.md` open in a second window, at the Firm settings block.
- Notifications off, other tabs closed, and your account name, email address and list of past chats out of view.
- The text enlarged enough to read on a phone.

## Outline

### 0:00 Opening (read this)

> Every month end and every BAS quarter, a bookkeeper on your team writes the same email: we're still waiting for your credit card statement. Then they write it again a week later, a little firmer.
>
> In this video Claude drafts those reminders from your list of open requests, one email per client, and a person on your team reads and sends each one. Nothing goes out on its own.
>
> I'm [name]. [One line on your background.] I'm starting a practice that helps Australian bookkeeping and accounting firms of 5 to 50 people put Claude to work on their own processes. I'm independent and not affiliated with or endorsed by Anthropic. Everything on screen today is made-up sample data.

### 0:45 The list today

- Set the scene: it is Monday 7 December 2026, and a made-up firm, Maplewick Bookkeeping, is finishing its clients' November books.
- Open `open-document-requests.csv`. It has 14 open requests across three clients, with the date each was first asked for and how many reminders have gone out.
- Say where a real firm's list comes from: an export from its practice software, a spreadsheet, or notes kept beside Xero or MYOB. The same list works before a BAS quarter.
- Point out what a person does by hand: group by client, decide the tone, work out a date, write the email.

### 1:45 What a skill is

- A skill is a folder holding one file of written instructions. Claude follows it when a request matches.
- Show the Firm settings block: the tone bands, the ask-by date, the partner who signs the firmest emails, and how clients should send documents.
- Say that this block is where a firm's own rules go.

### 3:00 Run it

- Attach the three files and type the sentence for this skill from the table in `practice_lab/README.md`. Keep the part that sets the date, or the dates in the drafts will differ from the answer key.
- Show the summary table first: one row per client, with the tone, the sender and the last reminder date.
- Show that there is one draft per client that owes something, and none for the clients that owe nothing.

### 4:30 Read one draft aloud

Use the firmest one.

- It lists every open item, oldest first, with what each one holds up.
- It gives an ask-by date and says what happens to the reports without the documents.
- It asks the client not to type account or card numbers into an email.
- It is marked as a draft, and the partner signs it.

### 6:15 What a person checks

Go through the list at the end of the output.

- Is each item still outstanding? The export may be days old.
- Was the client contacted in the last day or two? If so, hold the draft.
- Does the tone suit this client? Edit by hand.

### 7:45 Change one setting

- Change one line in the Firm settings block, such as how clients should send documents or where the tone steps up.
- Run it again and show what changed in the drafts.

### 9:00 What it does not do

- It does not send anything.
- It does not know what arrived after the export was made.
- It has no public holiday calendar, so a person checks the dates around Australia Day and Easter.
- It gives no tax or BAS advice. It only asks for records.
- It can be wrong. Say which failures you saw in your own runs, and what you changed.

### 10:00 Using it in your firm

- Use it in the firm's own workspace, under the firm's AI policy. Point to video 1. Keep the short record from rule 3 in the client's file: which tool, what for, who checked.
- Say: "A client's records go into an AI tool, or in front of me, only after that client has agreed." A request list with client names on it counts as client information. Until those clients agree, use the sample data or a list that nobody could link to a client.
- Show the upload steps, and say the date you checked them.

### 10:45 Close (read this)

> That's the whole workflow: a list of open requests in, one draft per client out, and a person who reads and sends each one.
>
> The skill file and the sample data are free, and the link is in the description. Try it on the sample data first, then put your own firm's wording into the settings block. Your clients' details go in only once those clients have agreed.
>
> Next week: which client data can go into Claude, and which should stay out. If that's useful to you, subscribe so you see it.

## Description

> Claude drafts one reminder email per client for the documents they still owe, and a person on your team reads and sends each one. Shown on made-up sample data.
>
> Free skill file and sample data: [link]
>
> Recorded [date]. Menus and settings change often, so check anything dated.
>
> This video is general information, not accounting, tax or legal advice. No time or cost saving is claimed. I am not a registered tax agent or BAS agent. Your firm's registered agent decides every tax and GST rule and checks the work.
>
> [Your firm] is independent and is not affiliated with or endorsed by Anthropic. Claude is a trademark of Anthropic, PBC.

Add chapter times from the finished video.

## After you publish

- [ ] Post on LinkedIn with the link.
- [ ] Cut two Shorts: one draft read aloud, and "what a person checks".
- [ ] After a week, record views, average watch time and link clicks.
