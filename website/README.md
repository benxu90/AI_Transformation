# Your website

This folder is a finished website: one page that explains how you work with a firm, step by step, the terms for a working session, and the free readiness scorecard. It is written for Australian firms. There is nothing to install or build. You fill in one file, then put the folder on a web host.

You do not need the website to start conversations. Talk to people first.

## Look at it

- **On your computer:** on GitHub, choose Code, then Download ZIP. Unzip it, open the `website` folder and double-click `index.html`. It opens in your browser.
- **In Claude:** a private copy is saved in your Claude account under the title "AI workflows for Australian bookkeeping and accounting firms". Only you can open it, so a firm cannot read your terms or your prices there. It does not change when you change this folder, so ask Claude to update it after you fill in the settings. The files to download do not open inside Claude, so try those links on your computer.

A note at the top of the main page and the terms page lists what is still missing. The note disappears once the settings are filled in.

## Fill it in

Everything about you is in one file, [`site-settings.js`](site-settings.js). All three pages read it. Give Claude the answers and ask it to fill them in, or edit it yourself. To edit it, open it with a plain text editor such as Notepad. Do not double-click it.

| Setting | What to put in | Do you need it? |
|---|---|---|
| `yourName` | Your name | Yes |
| `background` | Two true sentences: one on your background, one on what you have built and tested yourself. Do the practice exercises before you write the second one. So far, Claude has built and tested the starter workflows | Yes |
| `bookingUrl` | The link where a firm books and pays for a working session. [`sales/booking-setup.md`](../sales/booking-setup.md) shows how to make one | Yes, unless firms book by email. Without it, the button writes to your email address |
| `email` | The address firms can write to. It is shown on the page and in the session terms, and it is how a firm asks for the audit. Message 12 in [`sales/outreach-messages.md`](../sales/outreach-messages.md) is the reply | Yes. A firm needs it to ask a question or to claim the refund |
| `sessionTimes` | When you hold sessions, for example "weekday mornings, Perth time". Say whose time it is, because the states differ | No |
| `pricesValidFrom` | The month your prices apply from | Yes |
| `gstLine` | The line about GST that stands beside your prices. Ask your accountant whether you are registered. The file gives the two lines to choose from | Yes |
| `abnName` and `abn` | The name and the number on your ABN record. They are used in the session terms, and the ABN is also shown at the foot of the main page | Before a firm can book |
| `homeState` | The state or territory whose law applies to the session terms | Before a firm can book |
| `sessionTermsFrom` | The day the session terms start. Fill it in before `bookingUrl`, once a lawyer has reviewed the terms. Until then the terms page says that it is a draft, and no firm should pay under a draft | Before a firm can book |
| `firmName` | Your business name, once you have chosen one. Until then the site uses your own name | No |
| `reviewCallUrl` | The link where someone books a 15-minute call about a scorecard result | No |
| `youtubeUrl` | Your YouTube channel | No |
| `seatPriceCheckedOn` and `trainingFactCheckedOn` | The day you last read each fact on Anthropic's own pages. The second date also stands beside the sentences about where data is stored and about the Xero and MYOB connections | Update both before you go live |
| `takenAnthropicCourse` | `true` once you have taken Anthropic's free course and tried its plugin. The page then shows one more answer | No |

What you put in this file is public once the site is online. While this repository is public, so is this file, beside your price notes and your sales scripts. Make the repository private first (step 1 in the [main README](../README.md)), or fill in a copy of the whole repository on your computer. The commands below work there too, but not in a copy of `website/` alone.

## Before it goes online

1. **Fill in the settings.** The page tells a sceptical owner to read about your background, so do not go online without those two sentences.
2. **Settle GST with your accountant.** If you are registered, a public page has to show the full price with GST included, because a sole practitioner or a partnership may read it. In that case, first follow the steps under ["If you register for GST"](#if-you-register-for-gst).
3. **Put your name in the policy template.** The Word file and the PDF in `files/` still say `[Your firm]` at the bottom. After you fill in the settings, ask Claude to run `bash content/free-files/build/final.sh`. It takes your name from the settings.
4. **Decide on the refund, the credit and the changes.** The page promises to refund the session fee if the workflow has not run by the end of the session, to take that fee off the audit price if a firm goes on, and to refund a cancellation made at least 24 hours ahead. Keep each promise, or take it out of every document that has it. If you take out the refund or the changes, also ask Claude to delete their sentences near the top of `tools/check_website.py`, or the check keeps asking for them.
5. **Read the facts again.** They are the seat price, the statement about training on business data, the sentence about where Anthropic stores data, the sentence about the Xero and MYOB connections, and the Tax Practitioners Board's guidance. The sources are in [`launch_kit/product-facts.md`](../launch_kit/product-facts.md) and [`launch_kit/australian-facts.md`](../launch_kit/australian-facts.md). Then change the two dates in the settings.
6. **Ask a lawyer to read the terms and the data promises.** The terms are in [`contracts/working-session-terms.md`](../contracts/working-session-terms.md), and the page says that a firm agrees to them when it books. The data promises are under "In every step" and "Sensitive data stays out", in the answers about client data, in the working session and at the end of the audit and the rollout. They come from the price sheet, [`contracts/data-handling-statement.md`](../contracts/data-handling-statement.md), the "what to bring" note and the conversation guide. "Your booking details", at the end of the terms page, is a promise too. It is not in the contract, so send the lawyer that text as well. No lawyer has reviewed any of them.
7. **Copy the final terms to the site.** Run `python3 tools/make_terms_page.py` after every change to the contract, or ask Claude to. It copies the clauses to `session-terms/index.html`, without the notes for the lawyer and for you.
8. **Run the check.** `python3 tools/check_website.py` compares the page with your price sheet, the session terms and the wording your documents share, tests the links between pages, looks for American words and dates, looks for slips in your settings, and lists what is still to fill in. It also compares the prices in your pages, contracts and messages for firms with the price sheet. You can ask Claude to run it.
9. **Click every link** once on a phone and once on a computer. On a phone the longer parts fold under their headings, so open each one.

## Put it online

Any web host that serves a folder of files will do. This is often called static hosting. Upload `index.html`, `site.css`, `site-settings.js`, and the `fonts/`, `session-terms/`, `scorecard/` and `files/` folders, arranged as they are here. Leave this README out. It holds notes for you, and anyone could open it.

- Choose a web address without "Claude" or "Anthropic" in it.
- Ask Anthropic whether a plain mention of Claude on the site is fine. Its guidelines allow use "only in materials we approve beforehand". The question is ready in [`sales/three-inquiries.md`](../sales/three-inquiries.md).
- No host has been tried yet. Tell Claude which one you want and ask for the steps.
- The pages set no cookies, have no forms and no visitor tracking, and load nothing from other websites. The terms page says which details the booking tools hold. Before you add an email list or visitor statistics, or change the booking tools, ask your lawyer whether you need a longer privacy notice.

## When something changes

| What changes | What to do |
|---|---|
| **Your first client has paid** | Change what is no longer true in `index.html`: "I'm starting a practice that helps" (once in the opening, and twice in the descriptions at the top of the file, which search engines and link previews show), "I'm starting this practice on my own" under About, and the answer to "Have you done this before?". Search for "starting a practice" and "starting this practice", because the page has curly apostrophes. Then delete the rule about "I help" in `tools/check_website.py`. |
| **A price** | Follow the steps under ["Change a price"](#change-a-price). |
| **You register for GST** | Follow the steps under ["If you register for GST"](#if-you-register-for-gst). |
| **The session terms** | Change the contract, then run the command in step 7 above. The main page repeats the refund, the credit, changing or cancelling, recording, where data is stored and the tax line. If one of these changed, ask Claude to change it in every document that has it, and near the top of `tools/check_website.py`. Run the check. |
| **The look** | The colours, the fonts and the buttons of all three pages are in `site.css`. The brand colour is dark yellow, `#DDB300`. It marks where a person decides or acts, and nothing else. Use it as a filled area with dark text on it, never for text on white, where it is too pale to read. What only one page needs is at the top of that page. The rules for the colour are in [`content/brand-colour.md`](../content/brand-colour.md). |
| **What a step includes** | Change the page in `sales/` first, then this page to match. |
| **An answer, a data promise or a scorecard question** | The site repeats answers from the [conversation guide](../sales/conversation-guide.md), promises from the [data-handling statement](../contracts/data-handling-statement.md) and the questions in the [scorecard file](../launch_kit/4-readiness-scorecard.md). If you change one of these, change the site to match. Then open the scorecard and use it once to its result: one missing comma or an extra quotation mark stops it. |
| **The policy template** | Rebuild it with the command in step 3 above. The same command refreshes the copies in `files/`. |
| **Your business name** | Register it with ASIC first. Then fill in `firmName` and run the command in step 3 above, so that the policy template shows it too. Nothing else on the site needs to change. |

## Change a price

A price stands in many files, and these steps take the old one out of all of them. So start on the day the new price applies, not before. Give Claude the new amount and that date, and ask it to follow steps 1 to 5. Step 6 is yours, on the same day.

1. **The price sheet.** Start with [`launch_kit/2-price-sheet.md`](../launch_kit/2-price-sheet.md), because every other price is copied from it. Change the price in the table, under "Payment" and in the notes, which also give its total with GST. Change the month at the top too, if you have filled it in.
2. **The website.** Change every place in `index.html` that shows the price, and the fee at the top of `session-terms/index.html`. The answer to "Have you done this before?" gives a reason for the session's price. Once that reason is no longer true, the answer needs new words from you, here and in [`sales/conversation-guide.md`](../sales/conversation-guide.md).
3. **The settings.** Put the month when the new prices start in `pricesValidFrom`. If the session's fee changes and `sessionTermsFrom` has a date, put the new start date of the terms there. If it is empty, leave it empty. The terms page then says that it is a draft, which is true until a lawyer has reviewed the terms.
4. **Every other file,** except `reports/` and the US notes in `research_notes/`, which are a record.
   - Look in `sales/`, `contracts/`, the rest of `launch_kit/`, the Australian research note, the main `README.md` and `CLAUDE.md`.
   - Search for the old price with GST and without it. Leave out the dollar sign, because the statement of work puts a bracket after it.
   - Read each place before you change it. The same number can be another seller's price, a fine or part of a colour code, and a sentence about the first five firms needs new words.
   - Work out again what comes from the price: the card fees from the full price, and the hourly rates from the price without GST. To find the rates, search for "an hour".
5. **The commands.** Run `python3 tools/make_terms_page.py`, `python3 tools/make_word_copies.py` and `python3 tools/check_website.py`. The second one writes every Word copy again, and stops if somebody changed one in Word. The check looks for old prices on the website and in the pages, contracts, messages and answers for firms. It does not read your own notes.
6. **What is outside this folder.** Upload the website again. If you saved a PDF of a page for firms, or a payment link, make it again, because the old one keeps the old price. If the session's fee changes, change your booking page on the same day, because nothing in this folder does. Only you can set the price it charges, and the amounts in its text change too (steps 5 and 3 of [`sales/booking-setup.md`](../sales/booking-setup.md)).

A firm that already has your quote keeps its price. A firm's credit is always the amount that it paid for its own session.

### If you register for GST

From the day your registration starts, every price is its total with GST, which is the price plus 10%. The totals are in the notes on the price sheet. Follow the six steps above on that day. Do these as well, before the commands in step 5, because the commands copy the GST line too:

- **The GST line.** Put "Prices include GST." in `gstLine` and on your booking page. Then search for `[GST line]` and for "not registered for GST", and put the new line in every page, contract and message for firms. The services agreement has its own words for it, in its notes.
- **What stays the same.** Leave every hourly rate as it is, and the comparison in the Australian research note too. You do not keep the GST, and most of the other sellers' prices are shown without it.
- **`CLAUDE.md`.** Write there that the prices include GST, so that nobody adds it a second time.
- **Your invoices.** Call them tax invoices from that day.
- **Work that is already agreed.** Section 2.5 of the agreement that the firm signed says what happens to its fee.
