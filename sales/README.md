# Sales

Everything needed to get from a list of names to a first paid working session.

| File | Use it for |
|---|---|
| [`outreach-messages.md`](outreach-messages.md) | The messages you send, in the order to use them |
| [`conversation-guide.md`](conversation-guide.md) | The 20-minute conversation with a firm owner, and honest answers to the questions you will hear |
| [`working-session-runsheet.md`](working-session-runsheet.md) | Booking and running the $200 working session, minute by minute |
| [`working-session-what-to-bring.md`](working-session-what-to-bring.md) | The note a firm gets before its session: who attends, what to prepare, what to leave out |
| [`audit-one-page.md`](audit-one-page.md) | The audit described on one page, to send to a firm that asks |
| [`three-inquiries.md`](three-inquiries.md) | Emails to send in week one: an attorney, an insurance broker and Anthropic |
| [`pipeline-template.csv`](pipeline-template.csv) | The column layout for your list of contacts |
| [`word/`](word/) | Word copies of the pages you send to a firm: the price sheet, the audit on one page and the "what to bring" note |

The Word copies have the "Notes for you" sections removed. Fill in the brackets before you send one. If you change a source file, ask Claude to run `python3 tools/make_word_copies.py` so that the Word copy matches.

## Your pipeline sheet

**Keep your real list outside this repository.** This repository was public on GitHub when these files were written, so anything saved here can be read by anyone. Copy `pipeline-template.csv` into a private spreadsheet and keep names, firms and conversation notes there.

Put every person you might contact in the sheet before you write to any of them. Aim for 60 names on day one.

Use one of these values in the `status` column so the list can be counted:

| Status | Meaning |
|---|---|
| to contact | On the list, not yet written to |
| contacted | First message sent |
| followed up | Your one follow-up is sent |
| replied | They answered, with no time agreed yet |
| conversation booked | A time is agreed |
| conversation held | You have talked |
| session booked | Working session paid for |
| session delivered | Working session done |
| audit proposed | Scope and price sent |
| audit sold | Signed, first payment received |
| not now | They declined or went quiet after the follow-up |

## The four numbers to read every Friday

1. Messages sent this week (target: 25)
2. Conversations held this week (target: 3 in week one, 5 in week two, then 6 a week)
3. Working sessions booked in total (month-one target: 5)
4. People who asked what you offer, as a share of conversations held

The fourth number tells you whether the problem is real to the people you are talking to. If it stays near zero after ten conversations, change who you are talking to before you change the messages.
