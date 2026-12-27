# Your website

This folder is a finished website: one page that explains how you work with a firm, step by step, and the free readiness scorecard. There is nothing to install or build. You fill in one file, then put the folder on a web host.

You do not need the website to start conversations. Send your messages first.

## Look at it

- **On your computer:** download this folder and double-click `index.html`. It opens in your browser.
- **In Claude:** a private copy is saved as a page in your Claude account. Only you can open it. The files to download do not open inside Claude, so try those links on your computer.

A note at the top of the page lists what is still missing. The note disappears once everything is filled in.

## Fill it in

Everything about you is in one file, [`site-settings.js`](site-settings.js). Both pages read it. Edit it yourself, or give Claude the answers and ask it to fill them in.

| Setting | What to put in | Do you need it? |
|---|---|---|
| `yourName` | Your name | Yes |
| `background` | Two true sentences: one on your background, one on what you have built and tested | Yes |
| `bookingUrl` | The link where a firm books and pays for a working session | This or an email address |
| `email` | The address firms can write to. It is shown on the page | This or a booking link |
| `pricesValidFrom` | The month your prices apply from | Yes |
| `firmName` | Your business name, once you have chosen one. Until then the site uses your own name | No |
| `reviewCallUrl` | The link where someone books a 15-minute call about a scorecard result | No |
| `youtubeUrl` | Your YouTube channel | No |
| `seatPriceCheckedOn` and `trainingFactCheckedOn` | The day you last read each fact on Anthropic's own pages | Update both before you go live |
| `takenAnthropicCourse` | `true` once you have taken Anthropic's free course and tried its plugin. The page then shows one more answer | No |

What you put in this file is public once the site is online. It is also public now, for as long as this repository is public.

## Before it goes online

1. **Fill in the settings.** The page tells a skeptical owner to read about your background, so do not go online without those two sentences.
2. **Decide on the refund.** The page promises to refund the $200 if the workflow has not run by the end of the session. Keep that promise, or take the sentence out of every document that has it.
3. **Read the two facts about Claude again.** They are the seat price and the statement about training on business data. The sources are in [`launch_kit/product-facts.md`](../launch_kit/product-facts.md). Then change the two dates in the settings.
4. **Ask your attorney to read the data promises.** They are under "In every step" and in the answer about client data. They match your price sheet, and no lawyer has reviewed them.
5. **Run the check.** `python3 tools/check_website.py` compares the page with your price sheet and the wording your documents share, tests the links between pages, and lists what is still to fill in. You can ask Claude to run it.
6. **Click every link** once on a phone and once on a computer.

## Put it online

Any web host that serves a folder of files will do. This is often called static hosting. Upload everything in this folder, and keep the `scorecard/` and `files/` folders inside it. This README does not need to be uploaded.

- Choose a web address without "Claude" or "Anthropic" in it.
- No host has been tried yet. Tell Claude which one you want and ask for the steps.
- The pages set no cookies, have no forms and no visitor tracking, and load nothing from other websites. Before you add a booking tool, an email list or visitor statistics, ask your attorney whether you need a privacy notice.

## When something changes

| What changes | What to do |
|---|---|
| **Your first client has paid** | On the page, change "I'm starting a practice that helps" to "I help", and rewrite the answer to "Have you done this before?" so that it is true again. Then delete the rule about "I help" in `tools/check_website.py`. |
| **A price** | Change [`launch_kit/2-price-sheet.md`](../launch_kit/2-price-sheet.md) first, then the page. Run the check. |
| **What a step includes** | Change the page in `sales/` first, then this page to match. |
| **The policy template** | Rebuild it as `CLAUDE.md` describes. The copies in `files/` are refreshed by the same command. |
| **Your business name** | Fill in `firmName`. Nothing else on the site needs to change. |
