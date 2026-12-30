# Your website

This folder is a finished website called "Marketing and sales workflows your own team runs". It has four pages, written for Australian businesses:

| Page | File | What it does |
|---|---|---|
| **Main page** | `index.html` | Short and mostly pictures. It shows one desk and four jobs before and after, on sample data from an invented sign maker. Then come the steps and their prices |
| **Details** | `details/index.html` | Everything each step includes, your rules, one whole example and the questions owners ask. Each part is one line that opens |
| **Session terms** | `session-terms/index.html` | The terms for a working session, copied from the contract |
| **Scorecard** | `scorecard/index.html` | The free readiness scorecard |

There is nothing to install or build. You fill in one file, then put the folder on a web host.

You do not need the website to start conversations. Talk to people first.

## Look at it

- **On your computer:** on GitHub, choose Code, then Download ZIP. Unzip it, open the `website` folder and double-click `index.html`. It opens in your browser.
- **In Claude:** a private copy is saved in your Claude account under the same title. Only you can open it, so nobody else can read your terms or your prices there. It does not change when you change this folder, so ask Claude to update it after you fill in the settings. The files to download do not open inside Claude, so try those links on your computer.

A note at the top of the main page lists what is still missing. It disappears once the settings are filled in.

## Fill it in

Everything about you is in one file, [`site-settings.js`](site-settings.js). All four pages read it. Give Claude the answers and ask it to fill them in, or edit it yourself. To edit it, open it with a plain text editor such as Notepad. Do not double-click it.

| Setting | What to put in | Do you need it? |
|---|---|---|
| `yourName` | Your name | Yes |
| `background` | Two true sentences: one on your background, one on what you have built and tested yourself. Do the practice exercises before you write the second one. So far, Claude has built and tested the starter workflows | Yes |
| `bookingUrl` | The link where someone books and pays for a working session. [`sales/booking-setup.md`](../sales/booking-setup.md) shows how to make one | Yes, unless people book by email. Without it, or while `sessionTermsFrom` is empty, the button writes to your email address |
| `email` | The address people can write to. The main page, the details page and the session terms show it, and it is how a business asks for the audit. Message 12 in [`sales/outreach-messages.md`](../sales/outreach-messages.md) is the reply | Yes. A visitor needs it to ask a question or to claim the refund. [`sales/email-setup.md`](../sales/email-setup.md) shows how to get one |
| `sessionTimes` | When you hold sessions, for example "weekday mornings, Perth time". Say whose time it is, because the states differ | No |
| `pricesValidFrom` | The month your prices apply from | Yes |
| `gstLine` | The line about GST that stands beside your prices. It says that you are not registered, as on 30 December 2026. The file also gives the line for a registered business | Yes, and it is filled in |
| `abnName` and `abn` | The name and the number on your ABN record. They are used in the session terms, and the ABN is also shown at the foot of the main page and the details page | Before anyone can book |
| `homeState` | The state or territory whose law applies to the session terms | Before anyone can book |
| `sessionTermsFrom` | The day the session terms start. Fill it in before `bookingUrl`, once a lawyer has reviewed the terms. Until then the terms page says that it is a draft, and nobody should pay under a draft | Before anyone can book |
| `firmName` | Your business name, once you have chosen one. Until then the site uses your own name | No |
| `reviewCallUrl` | The link where someone books a 15-minute call about a scorecard result | No |
| `youtubeUrl` | Your YouTube channel | No |
| `seatPriceCheckedOn` and `trainingFactCheckedOn` | The day you last read each fact on Anthropic's own pages. The second date stands beside two facts: model training, and where data is stored | Update both before you go live |
| `takenAnthropicCourse` | `true` once you have taken Anthropic's free course, AI Fluency for Small Business. The details page then shows one more answer, which calls the course a good starting point | No |

What you put in this file is public once the site is online. While this repository is public, so is this file, beside your price notes and your sales scripts. Make the repository private first (step 1 in the [main README](../README.md)), or fill in a copy of the whole repository on your computer. The commands below work there too, but not in a copy of `website/` alone.

## Before it goes online

1. **Fill in the settings.** A careful owner looks for the words about your background, so do not go online without those two sentences.
2. **Check that the GST line is still true.** It says that you are not registered. If you have registered by now, first follow the steps under ["If you register for GST"](#if-you-register-for-gst), because a public page then has to show the full price with GST included: a sole trader or a partnership may read it. Your accountant can tell you when you have to register.
3. **Put your name in the policy template.** The Word file and the PDF in `files/` still say `[Your firm]` at the bottom. After you fill in the settings, ask Claude to run `bash content/free-files/build/final.sh`. It takes your name from the settings.
4. **Decide on the refund, the credit and the changes.** Both the main page and the details page promise to refund the session fee if the workflow has not run by the end of the session, and to take that fee off the audit price if a business goes on. The details page also promises to refund a cancellation made at least 24 hours ahead. Keep each promise, or take it out of every document that has it. If you take out the refund or the changes, also ask Claude to delete their sentences near the top of `tools/check_website.py`, or the check keeps asking for them.
5. **Read the facts again.** They are the seat price, the statement about training on business data, where Anthropic stores data, what its Small Business plugin does, and each Australian rule that the details page names. The sources are in [`launch_kit/product-facts.md`](../launch_kit/product-facts.md) and [`launch_kit/australian-facts.md`](../launch_kit/australian-facts.md). Then change the two dates in the settings. The dates beside the Australian rules and the government programs stand in the questions in `details/index.html`, so change those there.
6. **Ask a lawyer to read the terms, the policy template and the data promises.** The terms are in [`contracts/working-session-terms.md`](../contracts/working-session-terms.md), and the details page says that a business agrees to them when it books. The data promises are on the details page: in the rules, in the answers about customers' details, in the working session, and at the end of the audit and the rollout. The main page has a short form of them. They come from the price sheet, [`contracts/data-handling-statement.md`](../contracts/data-handling-statement.md), the "what to bring" note and the conversation guide. "Your booking details", at the end of the terms page, is a promise too. It is not in the contract, so send the lawyer that text as well. No lawyer has reviewed any of them.
7. **Copy the final terms to the site.** Run `python3 tools/make_terms_page.py` after every change to the contract, or ask Claude to. It copies the clauses to `session-terms/index.html`, without the notes for the lawyer and for you.
8. **Run the check.** `python3 tools/check_website.py` compares the main page and the details page with your price sheet, the session terms and the wording your documents share. It counts the practice files again and looks in the answer key, because the main page shows those numbers. It tests the links between pages, looks for words and dates that do not belong there and for slips in your settings, and lists what is still to fill in. It also compares the prices in your pages, contracts and messages for a business with the price sheet. You can ask Claude to run it.
9. **Click every link** once on a phone and once on a computer. On the details page, open every line. On the main page, press "Before" and "After" under each picture.

## Put it online

Any web host that serves a folder of files will do, often called static hosting. Upload `index.html`, `site.css`, `site-settings.js`, and the `details/`, `session-terms/`, `scorecard/`, `files/` and `fonts/` folders, arranged as they are here. Leave this README out. It holds notes for you, and anyone could open it.

- Use the web address that you bought for your email, without "Claude" or "Anthropic" in it.
- Ask Anthropic whether a plain mention of Claude on the site is fine. Its guidelines allow use "only in materials we approve beforehand". The question is ready in [`sales/three-inquiries.md`](../sales/three-inquiries.md).
- **Keep your email working.** Your web address carries your email too. When you point it at the host, add the records that the host asks for and leave all MX and TXT records alone. If the host wants you to change the nameservers, copy those records to it first, from your own list at VentraIP, because two of them hold codes that are only yours. What all five mail records do is in [`sales/email-setup.md`](../sales/email-setup.md).
- No host has been tried yet. Tell Claude which one you want and ask for the steps.
- The pages set no cookies, have no forms and no visitor tracking, and load nothing from other websites. The terms page says which details the booking tools hold. Before you add an email list or visitor statistics, or change the booking tools, ask your lawyer whether you need a longer privacy notice.

## When something changes

| What changes | What to do |
|---|---|
| **Your first client has paid** | Change what is no longer true. In `index.html`: "I'm starting a practice that sets up" (once in the opening, and twice in the descriptions at the top of the file, which search engines and link previews show). In `details/index.html`: "I'm starting a practice that sets up" and the answer to "Have you done this before?". Search both files for "starting a practice", because the pages have curly apostrophes. Once you have counted something for a client, change "I have no results to show yet" in both files too. Then ask Claude to change the same sentences in the price sheet, `sales/`, `content/`, `CLAUDE.md` and near the top of `tools/check_website.py`, and to delete its rule about "I help". |
| **A price** | Follow the steps under ["Change a price"](#change-a-price). |
| **You register for GST** | Follow the steps under ["If you register for GST"](#if-you-register-for-gst). |
| **The session terms** | Change the contract, then run the command in step 7 above. The details page repeats the refund, the credit, changing or cancelling, recording and where data is stored. The main page repeats the refund and the credit. If one of these changed, ask Claude to change it in every document that has it, and near the top of `tools/check_website.py`. Run the check. |
| **The look** | The colours, the fonts and the buttons of all four pages are in `site.css`. The brand colour is dark yellow, `#DDB300`. It marks where a person decides or acts, and nothing else. Use it as a filled area with dark text on it, never for text on white, where it is too pale to read. What only one page needs is at the top of that page. The rules for the colour are in [`content/brand-colour.md`](../content/brand-colour.md). |
| **What a step includes** | Change the page in `sales/` first, then `details/index.html` to match. The main page has one line about each step, so read that too. |
| **The practice data or a starter workflow** | The pictures on the main page show rows, drafts and counts from the practice lab. The check compares the counts. Ask Claude to compare the drafts too. |
| **An answer, a data promise or a scorecard question** | The site repeats answers from the [conversation guide](../sales/conversation-guide.md), promises from the [data-handling statement](../contracts/data-handling-statement.md) and the questions in the [scorecard file](../launch_kit/4-readiness-scorecard.md). If you change one of these, change the site to match. Then open the scorecard and use it once to its result: one missing comma or an extra quotation mark stops it. |
| **The policy template** | Rebuild it with the command in step 3 above. The same command refreshes the copies in `files/`. |
| **Your business name** | Register it with ASIC first. Then fill in `firmName` and run the command in step 3 above, so that the policy template shows it too. Nothing else on the site needs to change. |

## Change a price

A price stands in many files, and these steps take the old one out of all of them. So start on the day the new price applies, not before. Give Claude the new amount and that date, and ask it to follow steps 1 to 5. Step 6 is yours, on the same day.

1. **The price sheet.** Start with [`launch_kit/2-price-sheet.md`](../launch_kit/2-price-sheet.md), because every other price is copied from it. Change the price in the table, under "Payment" and in the notes, which also give its total with GST. Change the month at the top too, if you have filled it in.
2. **The website.** Change every place in `index.html` and in `details/index.html` that shows the price, and the fee at the top of `session-terms/index.html`. On the main page, the session's price also stands in the heading at the end, in the refund and in the credit. Leave the amounts in the pictures alone: they are the invented sign maker's. On the details page, read the answer to "Have you done this before?". If it gives a reason for the price that is no longer true, it needs new words from you, here and in [`sales/conversation-guide.md`](../sales/conversation-guide.md).
3. **The settings.** Put the month when the new prices start in `pricesValidFrom`. If the session's fee changes and `sessionTermsFrom` has a date, put the new start date of the terms there. If it is empty, leave it empty. The terms page then says that it is a draft, which is true until a lawyer has reviewed the terms.
4. **Every other file,** except `reports/` and `research_notes/`, which are a record.
   - Look in `sales/`, `contracts/`, the rest of `launch_kit/`, the main `README.md` and `CLAUDE.md`.
   - Search for the old price with GST and without it. Leave out the dollar sign, because the statement of work puts a bracket after it.
   - Read each place before you change it. The same number can be another seller's price, a fine, an entry in the practice data or part of a colour code, and a sentence about the first five businesses needs new words.
   - Work out again what comes from the price: the card fees from the full price, and the hourly rates from the price without GST. To find the rates, search for "an hour". If the care plan's price changes, work out the yearly sum under "Watch the threshold" in [`sales/three-inquiries.md`](../sales/three-inquiries.md) again too.
5. **The commands.** Run `python3 tools/make_terms_page.py`, `python3 tools/make_word_copies.py` and `python3 tools/check_website.py`. The second one writes every Word copy again, and stops if somebody changed one in Word. The check looks for old prices on the website and in the pages, contracts, messages and answers for a business. It does not read your own notes.
6. **What is outside this folder.** Upload the website again. If you saved a PDF of a page for a business, or a payment link, make it again, because the old one keeps the old price. If the session's fee changes, change your booking page on the same day, because nothing in this folder does. Only you can set the price it charges, and the amounts in its text change too (steps 5 and 3 of [`sales/booking-setup.md`](../sales/booking-setup.md)).

A business that already has your quote keeps its price. Its credit is always the amount that it paid for its own session.

### If you register for GST

From the day your registration starts, every price is its total with GST, which is the price plus 10%. The totals are in the notes on the price sheet. Follow the six steps above on that day. Do these as well, before the commands in step 5, because the commands copy the GST line too:

- **The GST line.** Put "Prices include GST." in `gstLine` and on your booking page. Then search for "not registered" and for "no GST". Put the new line in every page, contract and message for a business, and correct the notes for you that say you are not registered. The services agreement has its own words for it, in its notes.
- **What stays the same.** Leave every hourly rate as it is, because you do not keep the GST. Leave the price beside the rate in [`launch_kit/1-audit-outline.md`](../launch_kit/1-audit-outline.md) too: it is the price without GST.
- **What has done its job.** In [`sales/three-inquiries.md`](../sales/three-inquiries.md), leave the email to your accountant as it is, and delete the note "Watch the threshold" under it.
- **`CLAUDE.md`.** Write there that you are registered and that the prices include GST, so that nobody adds it a second time.
- **Your invoices.** Call them tax invoices from that day, and take the old line about GST off them. [business.gov.au](https://business.gov.au/finance/payments-and-invoicing/how-to-invoice) lists what a tax invoice has to show. A business needs one before it can claim the GST back, and Stripe's receipt may not count as one. So send one yourself after each card payment too, or ask your accountant.
- **Work that is already agreed.** Section 2.5 of the services agreement that the business signed says what happens to its fee.
