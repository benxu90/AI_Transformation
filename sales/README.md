# Sales

Everything needed to get from a list of names to a first paid working session. The files are in the order you will use them.

| File | Use it for |
|---|---|
| [`email-setup.md`](email-setup.md) | Setting up an email address at your own web address, before you open Stripe and Cal.com |
| [`three-inquiries.md`](three-inquiries.md) | Four emails to send first: a lawyer, an insurance broker, Anthropic and your own accountant |
| [`booking-setup.md`](booking-setup.md) | Setting up the page where a business books a working session and pays for it |
| [`pipeline-template.csv`](pipeline-template.csv) | The column layout for your list of contacts |
| [`outreach-messages.md`](outreach-messages.md) | Who you may write to, and the messages you send, in the order to use them |
| [`conversation-guide.md`](conversation-guide.md) | The 20-minute conversation with an owner or general manager, and honest answers to the questions you will hear |
| [`working-session-what-to-bring.md`](working-session-what-to-bring.md) | The note a business gets before its session: who attends, what to prepare, what to leave out |
| [`working-session-runsheet.md`](working-session-runsheet.md) | Running the $300 working session, from the booking to the follow-up |
| [`audit-one-page.md`](audit-one-page.md) | The audit described on one page, to send to a business that asks |
| [`word/`](word/) | Word copies of the pages you send to a business: the price sheet, the audit on one page and the "what to bring" note |

The Word copies have the "Notes for you" sections removed. Save one under a new name and fill in the brackets before you send it. If you change a source file, ask Claude to run `python3 tools/make_word_copies.py` so that the Word copy matches.

## Your pipeline sheet

**Keep your real list outside this repository.** This repository was public on GitHub when these files were written, so anything saved here can be read by anyone. Copy `pipeline-template.csv` into a private spreadsheet and keep names, businesses and conversation notes there. Leave the names of a business's own customers out of it.

Put every person you might contact in the sheet before you write to any of them. Aim for 60 names on day one.

**Record why you may write to someone before you do.** Australia's Spam Act expects you to be able to show it. Fill in one of these columns:

- `how_i_know_them`, for someone you already know
- `introduced_by`, for someone who has said yes to hearing from you
- `where_address_was_published`, for a work address that the business itself has published for that role, with the date you saw it
- `said_yes_to_what_when_and_how`, for someone who told you in person or by phone that you may write, and for a yes to the summary

If all four are blank, do not write. When someone asks you to stop, put the date in `asked_me_to_stop`, change the status to "not now" and write nothing more. The rules are at the top of [`outreach-messages.md`](outreach-messages.md). You will ask every client to keep a record like this for its own list, so keep yours well.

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
| not now | They declined, went quiet after the follow-up or asked you to stop |

## The four numbers to read every Friday

1. Messages sent this week (target: 25)
2. Conversations held this week (target: 3 in week one, 5 in week two, then 6 a week)
3. Working sessions booked in total (month-one target: 5)
4. People who asked what you offer, as a share of conversations held

The fourth number tells you whether the problem is real to the people you are talking to. If it stays near zero after ten conversations, change who you are talking to before you change the messages. The `what_it_does` and `where_enquiries_and_quotes_live` columns show what the ones who asked have in common.
