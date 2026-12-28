# Your website

This folder is a finished website: one page that explains how you work with a firm, step by step, and the free readiness scorecard. There is nothing to install or build. You fill in one file, then put the folder on a web host.

You do not need the website to start conversations. Send your messages first.

## Look at it

- **On your computer:** download this folder and double-click `index.html`. It opens in your browser.
- **In Claude:** a private copy is saved in your Claude account under the title "AI workflows for bookkeeping and accounting firms". Only you can open it. It does not change when you change this folder, so ask Claude to update it after you fill in the settings. The files to download do not open inside Claude, so try those links on your computer.

A note at the top of the page lists what is still missing. The note disappears once the settings are filled in.

## Fill it in

Everything about you is in one file, [`site-settings.js`](site-settings.js). Both pages read it. Edit it yourself, or give Claude the answers and ask it to fill them in.

| Setting | What to put in | Do you need it? |
|---|---|---|
| `yourName` | Your name | Yes |
| `background` | Two true sentences: one on your background, one on what you have built and tested | Yes |
| `bookingUrl` | The link where a firm books and pays for a working session | This or an email address |
| `email` | The address firms can write to. It is shown on the page | This or a booking link. Best to fill in both: without an address, a firm with a question has no way to ask |
| `pricesValidFrom` | The month your prices apply from | Yes |
| `firmName` | Your business name, once you have chosen one. Until then the site uses your own name | No |
| `reviewCallUrl` | The link where someone books a 15-minute call about a scorecard result | No |
| `youtubeUrl` | Your YouTube channel | No |
| `seatPriceCheckedOn` and `trainingFactCheckedOn` | The day you last read each fact on Anthropic's own pages | Update both before you go live |
| `takenAnthropicCourse` | `true` once you have taken Anthropic's free course and tried its plugin. The page then shows one more answer | No |

What you put in this file is public once the site is online. It is also public now, for as long as this repository is public.

## Before it goes online

1. **Fill in the settings.** The page tells a skeptical owner to read about your background, so do not go online without those two sentences.
2. **Put your name in the policy template.** The Word file and the PDF in `files/` still say `[Your firm]` at the bottom. After you fill in the settings, ask Claude to run `bash content/free-files/build/final.sh`. It takes your name from the settings.
3. **Decide on the refund and the credit.** The page promises to refund the $200 if the workflow has not run by the end of the session, and to take the $200 off the audit price if a firm goes on. Keep both promises, or take them out of every document that has them.
4. **Read the two facts about Claude again.** They are the seat price and the statement about training on business data. The sources are in [`launch_kit/product-facts.md`](../launch_kit/product-facts.md). Then change the two dates in the settings.
5. **Ask your attorney to read the data promises.** They are under "In every step", in the answer about client data, in the working session (recording, and what to remove from examples) and at the end of the audit and the rollout. They come from the price sheet, [`contracts/data-handling-statement.md`](../contracts/data-handling-statement.md), the "what to bring" note and the conversation guide. No lawyer has reviewed them. Ask for [`contracts/working-session-terms.md`](../contracts/working-session-terms.md) to be cleared too, because the page says a firm agrees to those terms at booking. If you hold a session before that review is back, take "and agree by email to the session terms, which cover cancellation" out of the page until it is.
6. **Run the check.** `python3 tools/check_website.py` compares the page with your price sheet and the wording your documents share, tests the links between pages, and lists what is still to fill in. You can ask Claude to run it.
7. **Click every link** once on a phone and once on a computer.

## Put it online

Any web host that serves a folder of files will do. This is often called static hosting. Upload `index.html`, `site-settings.js`, and the `scorecard/` and `files/` folders, arranged as they are here. Leave this README out. It holds notes for you, and anyone could open it.

- Choose a web address without "Claude" or "Anthropic" in it.
- No host has been tried yet. Tell Claude which one you want and ask for the steps.
- The pages set no cookies, have no forms and no visitor tracking, and load nothing from other websites. Before you add a booking tool, an email list or visitor statistics, ask your attorney whether you need a privacy notice.

## When something changes

| What changes | What to do |
|---|---|
| **Your first client has paid** | Change what is no longer true in `index.html`: "I'm starting a practice that helps" (once in the opening, and twice in the descriptions at the top of the file, which search engines and link previews show), "I'm starting this practice on my own" under About, and the answer to "Have you done this before?". Then delete the rule about "I help" in `tools/check_website.py`. |
| **A price** | Change [`launch_kit/2-price-sheet.md`](../launch_kit/2-price-sheet.md) first, then the page. Run the check. |
| **What a step includes** | Change the page in `sales/` first, then this page to match. |
| **An answer, a data promise or a scorecard question** | The site repeats answers from the [conversation guide](../sales/conversation-guide.md), promises from the [data-handling statement](../contracts/data-handling-statement.md) and the questions in the [scorecard file](../launch_kit/4-readiness-scorecard.md). If you change one of these, change the site to match. |
| **The policy template** | Rebuild it with the command in step 2 above. The same command refreshes the copies in `files/`. |
| **Your business name** | Fill in `firmName`, then run the command in step 2 above, so that the policy template shows it too. Nothing else on the site needs to change. |
