# Start here: the first two weeks

This folder holds everything prepared for launching the business: the strategy, the documents you send, the scripts you say, and a practice lab. The first industry is bookkeeping and accounting firms of 10 to 50 people.

One thing decides whether this works: conversations with people who own those firms. Everything else here exists to start those conversations and to turn the good ones into paid work.

## Before you send the first message

1. **Decide whether this repository stays public.** It was public on GitHub on December 27, 2026, so anyone can read the strategy, the price notes and the scripts. A firm owner who looks you up could find the script next to the message you sent them. Making it private first is the safer choice. On GitHub, open the repository, then Settings, then General, then "Change repository visibility" at the bottom of the page.
2. **Write two true sentences about yourself:** one on your background and one on what you have built and tested. The messages ask for them. See [`content/name-and-positioning.md`](content/name-and-positioning.md).
3. **Use your own name.** Wherever a document says `[Your firm]`, put your own name until you have chosen a business name.

## The daily rule

Every weekday, before anything else, send five messages and update your pipeline sheet. If a day runs short, drop the video work before you drop the messages.

## Week 1

| Day | What you do | What is ready for you |
|---|---|---|
| 1 | Write down 60 people you could contact, in a private spreadsheet. Send the first five messages. Two or three of them can be the open offer of a first paid session, to the people who know you best. Send the request to an attorney. Update your LinkedIn profile. | [`sales/pipeline-template.csv`](sales/pipeline-template.csv), [`sales/outreach-messages.md`](sales/outreach-messages.md), [`sales/three-inquiries.md`](sales/three-inquiries.md), [`content/linkedin.md`](content/linkedin.md) |
| 2 | Send the other two inquiries: an insurance broker and Anthropic. Do practice exercises 1 and 2. | [`sales/three-inquiries.md`](sales/three-inquiries.md), [`practice_lab/README.md`](practice_lab/README.md) |
| 3 | Do practice exercises 3 and 4. Publish the first LinkedIn post. Start Anthropic's free AI Fluency for Small Business course and try its Small Business plugin, so that you can speak about both from experience. | [`content/linkedin.md`](content/linkedin.md) |
| 4 | Upload one starter skill to your own Claude account from its ZIP file. Then rehearse a full working session with a friend, on the sample data. Hold conversations as they get booked. | [`practice_lab/skill-zips/`](practice_lab/skill-zips/), [`sales/working-session-runsheet.md`](sales/working-session-runsheet.md), [`sales/conversation-guide.md`](sales/conversation-guide.md) |
| 5 | Record the first video. Read your four Friday numbers. | [`content/video-01-script.md`](content/video-01-script.md), [`content/free-files/`](content/free-files/) |

## Week 2

| Day | What you do | What is ready for you |
|---|---|---|
| 6 | Publish the first video with the free template, once the checks at the top of the script are done. Publish the second LinkedIn post. | [`content/video-01-script.md`](content/video-01-script.md) |
| 7–8 | Hold conversations. Send the follow-up the same day. Describe the working session to anyone who asks what you offer. | [`sales/conversation-guide.md`](sales/conversation-guide.md), [`sales/outreach-messages.md`](sales/outreach-messages.md) |
| 9 | Run your first working session, with someone who knows you. | [`sales/working-session-runsheet.md`](sales/working-session-runsheet.md), [`sales/working-session-what-to-bring.md`](sales/working-session-what-to-bring.md), [`contracts/working-session-terms.md`](contracts/working-session-terms.md) |
| 10 | Record the second video. Read your Friday numbers and your notes from every conversation so far. | [`content/video-02-outline.md`](content/video-02-outline.md), [`launch_kit/5-first-12-videos.md`](launch_kit/5-first-12-videos.md) |

**If the attorney or the broker has not answered by day 9.** Whether to run the session anyway is your decision. The session terms set the data rules and limit your liability, and insurance covers what the terms do not. Without them you rely on goodwill. What keeps the stakes low is how the first sessions run: with people who know you, in the firm's own account or on sample data, and on records with client details removed. If you are unsure, ask the attorney for a quick view on the session terms alone.

## Where you should be after two weeks

| Measure | Target |
|---|---|
| Messages sent | 50 |
| Conversations held | 8 |
| Working sessions booked | 2 |
| Videos published | 1, with the second recorded |
| Inquiries sent | 3 |
| Practice exercises done | 4 |

The month-one targets in the report are 20 conversations, 5 paid working sessions and 4 videos. That means about three conversations in week one, five in week two and six a week after that.

## Turning a file into something you can send

Most files here are plain text with light formatting marks. You do not send them as they are.

- **Messages.** Copy the text of a message into your email or LinkedIn, then fill in the brackets.
- **Pages for a firm.** Word copies of the price sheet, the audit on one page and the "what to bring" note are in [`sales/word/`](sales/word/). The notes meant only for you are already removed. Open one in Word or Google Docs, fill in the brackets and save it as a PDF.
- **Contracts.** Word copies for your attorney are in [`contracts/word/`](contracts/word/).
- **The policy template.** The Word document and the PDF in [`content/free-files/`](content/free-files/) are the versions to give away.
- **The website.** [`website/`](website/) is a finished site: one page that explains your process and prices step by step, and the scorecard. Fill in one settings file, then put the folder on a web host. [`website/README.md`](website/README.md) has the steps. You do not need it to start conversations.
- **The scorecard.** It is part of the website. Share the link to it once the site is online. Until then, offer the policy template at the end of a conversation. Do not send the file on its own: it takes your name and its links from the rest of the folder.
- **Starter skills.** The ZIP files in [`practice_lab/skill-zips/`](practice_lab/skill-zips/) are what a firm uploads before a working session.

If you change a source file, ask Claude to run `python3 tools/make_word_copies.py` so that the Word copy matches.

## Two things only you can decide

1. **Which industry to start with.** Everything here assumes bookkeeping and accounting firms, because that was the report's default. If you have better access to another kind of business, say so and the documents can be rebuilt for it.
2. **Your business name.** Work under your own name for now. See [`content/name-and-positioning.md`](content/name-and-positioning.md).

## What is in each folder

| Folder | Contents |
|---|---|
| [`reports/`](reports/) | The strategy report |
| [`launch_kit/`](launch_kit/) | Audit outline, price sheet, AI policy template, scorecard questions, the first 12 video topics, and a dated list of product facts with their sources |
| [`sales/`](sales/) | Messages, conversation guide, working-session run-sheet, the "what to bring" note, the audit on one page, and three inquiries to send |
| [`contracts/`](contracts/) | Drafts for an attorney: services agreement, audit statement of work, session terms, data-handling statement |
| [`content/`](content/) | Positioning, the first video script, an outline for the second, LinkedIn copy, and the policy template as a Word document and a PDF |
| [`website/`](website/) | The website: the page that explains how you work, the readiness scorecard, and the files firms can download |
| [`practice_lab/`](practice_lab/) | Fictional sample data, an answer key, four exercises and the starter skills as ZIP files |
| [`.claude/skills/`](.claude/skills/) | Four starter skills for the exercises and for client sessions |
| [`tools/`](tools/) | The scripts that write the Word copies and check the website |
| [`research_notes/`](research_notes/) | The research behind the report |

## What has been checked, and what has not

**Checked at the source on December 26 and 27, 2026.** Every fact about Claude's plans, seats, data handling and skills that these documents rely on. Each is listed with its source in [`launch_kit/product-facts.md`](launch_kit/product-facts.md). These change often, so check a fact again before you repeat it.

**Tested here.**

- The scorecard page: scores, result bands and the area to start with, for a set of test answers, in one browser (Chromium).
- The website: its prices and shared wording against the price sheet and the other documents, the links between its pages, and its layout at ten screen widths from 320 to 1920 pixels, in one browser (Chromium).
- The practice lab: the sample data is rebuilt identically on each run, a separate check found every planted exception, and a second Claude agent that had not seen the answer key matched it on all four exercises, in one run each. The results and their limits are in [`practice_lab/README.md`](practice_lab/README.md).
- The policy template: the Word document and the PDF are one page each and match the source text.
- The Word copies: each one-page document fits on one page when opened in LibreOffice.

**Not tested.**

- Uploading a skill ZIP file in the Claude app. Do this yourself on day 4.
- Any file in Microsoft Word, or the website in Safari, in Firefox or on a web host.
- The prices, the messages and the scorecard's score bands with real firms.

**Not verified.** Most market figures in the report and the research notes came from search-result excerpts and were not read at the source.

**Not reviewed by a lawyer.** The contract drafts, the policy template, and the data, refund and credit promises on the website.

**Not checked.** The name candidates, against trademarks, registries or domains.

## Working with Claude in this folder

Start a new session on this repository and ask for what you need. For example:

- "Adapt the outreach messages for a fractional CFO I know."
- "Here are my notes from today's conversation, with the names removed. Plan a working session from them."
- "Rebuild the examples for dental practices."

`CLAUDE.md` gives each new session the background, so you do not have to explain the business again. Keep real names and client material out of this folder while it is public.
