# Your website

This folder is a finished website called "Marketing and sales workflows your own team runs". It has four pages, written for Australian businesses:

| Page | File | What it does |
|---|---|---|
| **Main page** | `index.html` | Short and mostly pictures. It shows one desk and four jobs before and after, on screens of real programs with the sample data of an invented sign maker. Then come the steps and their prices |
| **Details** | `details/index.html` | Everything each step includes, your rules, one whole example and the questions owners ask. Each part is one line that opens |
| **Session terms** | `session-terms/index.html` | The terms for a working session, copied from the contract |
| **Scorecard** | `scorecard/index.html` | The free readiness scorecard |

There is nothing to install or build. You fill in one file, one command makes a ZIP file for your web host, and you upload that.

**It can go online before your lawyer answers.** Visitors can then read it and write to you, but nobody can book or pay. The site keeps back the session terms and the policy template until you say that a lawyer has read them. It needs your business email first, because its buttons write to you.

You do not need the website to start conversations. Talk to people first.

## Look at it

- **On your computer:** on GitHub, choose Code, then Download ZIP. Unzip it, open the `website` folder and double-click `index.html`. It opens in your browser.
- **In Claude:** a private copy is saved in your Claude account under the same title. Only you can open it, so nobody else can read your terms or your prices there. It does not change when you change this folder, so ask Claude to update it after you fill in the settings. The files to download do not open inside Claude, so try those links on your computer.

A note at the top of the main page lists what is still missing and what waits for a lawyer. Visitors never see it, because it is not in the copy that goes online.

## Fill it in

Everything about you is in one file, [`site-settings.js`](site-settings.js). All four pages read it. Give Claude the answers and ask it to fill them in, or edit it yourself. To edit it, open it with a plain text editor such as Notepad. Do not double-click it.

| Setting | What to put in | Do you need it? |
|---|---|---|
| `yourName` | Your name | Yes |
| `background` | Two true sentences: one on your background, one on what you have built and tested yourself. Do the practice exercises before you write the second one. So far, Claude has built and tested the starter workflows | Yes |
| `bookingUrl` | The link where someone books and pays for a working session. [`sales/booking-setup.md`](../sales/booking-setup.md) shows how to make one | Once a lawyer has read the terms. Until then the button writes to your email address |
| `email` | The email address people can write to. The main page, the details page and the session terms show it, and it is how a business asks for the audit. Message 12 in [`sales/outreach-messages.md`](../sales/outreach-messages.md) is the reply | Yes. A visitor needs it to ask a question or to claim the refund. [`sales/email-setup.md`](../sales/email-setup.md) shows how to get one |
| `sessionTimes` | When you hold sessions, for example "weekday mornings, Perth time". Say whose time it is, because the states differ | No |
| `pricesValidFrom` | The month your prices apply from | Yes |
| `gstLine` | The line about GST that stands beside your prices. It says that you are not registered, as on 30 December 2026. The file also gives the line for a registered business | Yes, and it is filled in |
| `abnName` and `abn` | The name and the number on your ABN record. They are used in the session terms. The ABN is also shown at the foot of the main page and the details page, as soon as you fill it in | Before anyone can book |
| `homeState` | The state or territory whose law applies to the session terms | Before anyone can book |
| `sessionTermsFrom` | The day the session terms start. Fill it in on that day, not earlier, once a lawyer has reviewed the terms, and before `bookingUrl`. Until then nobody can book. The terms page online shows "Your booking details" and says that the terms are not final yet | Before anyone can book |
| `policyTemplateReviewed` | `true` once a lawyer has reviewed the free policy template. Until then the site does not offer it | Before you give it away |
| `firmName` | Your business name, once you have chosen one. Until then the site uses your own name | No |
| `reviewCallUrl` | The link where someone books a 15-minute call about a scorecard result. It shows once `sessionTermsFrom` is filled in | No |
| `youtubeUrl` | Your YouTube channel | No |
| `seatPriceCheckedOn` and `trainingFactCheckedOn` | The day you last read each fact on Anthropic's own pages. The second date stands beside two facts: model training, and where data is stored | Update both before you go live |
| `takenAnthropicCourse` | `true` once you have taken Anthropic's free course, AI Fluency for Small Business. The details page then shows one more answer, which calls the course a good starting point | No |

What you put in this file is public once the site is online. While this repository is public, so is this file, beside your price notes and your sales scripts. Make the repository private first (step 1 in the [main README](../README.md)), or fill in a copy of the whole repository on your computer. The commands below work there too, but not in a copy of `website/` alone.

## Before it goes online

1. **Fill in the settings.** You need your name, your email address, the month of your prices and the two sentences about your background. A careful owner looks for those two, so do not go online without them.
2. **Check that the GST line is still true.** It says that you are not registered. If you have registered by now, first follow the steps under ["If you register for GST"](#if-you-register-for-gst), because a public page then has to show the full price with GST included: a sole trader or a partnership may read it. Your accountant can tell you when you have to register.
3. **Decide on the refund, the credit and the changes.** Both the main page and the details page promise to refund the session fee if the workflow has not run by the end of the session, and to take that fee off the audit price if a business goes on. The details page also promises to refund a cancellation made at least 24 hours ahead. Keep each promise, or take it out of every document that has it. If you take out the refund or the changes, also ask Claude to delete their sentences near the top of `tools/check_website.py`, or the check keeps asking for them.
4. **Read the facts again.** They are the seat price, the statement about training on business data, where Anthropic stores data, what its Small Business plugin does, and each Australian rule that the details page names. The sources are in [`launch_kit/product-facts.md`](../launch_kit/product-facts.md) and [`launch_kit/australian-facts.md`](../launch_kit/australian-facts.md). Then change the two dates in the settings. The dates beside the Australian rules and the government programs stand in the questions in `details/index.html`, so change those there.
5. **Know what no lawyer has read.** Your promises about customers' data, the refund and the credit stand on the site from the first day. Nobody can book or pay there yet, but a public promise counts all the same. So either wait for the lawyer, or go ahead and send the lawyer these pages now, together with the terms. "Once a lawyer has answered", below, says where the promises stand.
6. **Run the check.** `python3 tools/check_website.py` compares the main page and the details page with your price sheet, the session terms and the wording your documents share. It counts the practice files again and looks in the answer key, because the main page shows those numbers. It tests the links between pages, looks for words and dates that do not belong there and for slips in your settings. It lists what is still to fill in, and what waits for a lawyer. It also compares the prices in your pages, contracts and messages for a business with the price sheet. You can ask Claude to run it.
7. **Make the file for the web host.** `python3 tools/make_upload.py www.example.com.au`, with your own web address and `www.` in front, writes `website-upload.zip` beside this repository. It puts your settings into the pages, leaves out this README, the note at the top and whatever waits for a lawyer, and adds a title and a picture for links that people share. It stops if the check finds a problem, if something is still to fill in, or if a file lies in the folder that no page uses. You can ask Claude for the file.

## Put it online

These steps use [Netlify](https://www.netlify.com/), on its Personal plan: US$9 a month, about $14. You drop one file on a page, your mail records stay where they are, and you can go back to an older version. Nobody has tried the steps with a real account yet. Netlify is also changing its screens, so if a button is not there, send Claude a picture of what you see.

You need three things first: the web address that you bought for your email, your business email up to step 6 of [`sales/email-setup.md`](../sales/email-setup.md), and the ZIP file from step 7 above.

1. **Sign up** at `app.netlify.com/signup` with your business email address, on the Free plan for now. If you already have a Netlify login, do not open a second one, because it may be locked. Ask Claude first.
2. **Upload the file.** Choose **Drop files to deploy** and drop the ZIP file there as it is. If that does not work, or your computer has unpacked it already, drop the folder. Choose **Publish** if it asks. For now only you can open the site. Look at all four pages: main, details, session terms and scorecard. Are the two sentences about you true?
3. **Take the paid plan.** In the menu under your team name, open **Usage & billing**, then **Change plan**, and choose **Personal**. Leave **auto recharge** off, so that the bill cannot grow by itself. On the free plan every page shows a "Powered by Netlify" badge, and Netlify may take a site down without notice.
4. **Give it a name and make it public.** Open **Manage**, then your app. The name goes under **Name and address**. Under **Who can see it**, make the site public. Then open `[that name].netlify.app` on your phone.
5. **Add your web address** under **Name and address**, with `www.` in front, as a domain that you already own. If Netlify asks who runs your DNS, choose **External DNS provider**.
6. **Add two records at VentraIP,** in the list where your mail records stand. Take a picture of the list first. Delete any A, AAAA or ALIAS record with an empty host, and any record with the host `www`. Leave all MX and TXT records alone. At Netlify, **Pending DNS verification** shows its own values. If it offers ALIAS or A, take A. If a value differs from these, use Netlify's.

   | Record | Type | Host | Value | What it does |
   |---|---|---|---|---|
   | Website 1 | A | `@` or empty | `75.2.60.5` | Opens the site at your web address |
   | Website 2 | CNAME | `www` | `[the name from step 4].netlify.app` | Opens it with `www.` in front too |

7. **Check both.** Every MX and TXT record must still be there. Write from your business address to your personal one, and answer it. A few hours later, at most two days, your web address opens the site with `www.` and without it, with https in front.

**A few wrong choices would stop your email.** At Netlify, never choose **Set up Netlify DNS**. At VentraIP, never choose **VentraIP Hosting**, **Custom Nameservers**, **Park Domain** or forwarding. Each of them puts the list with your mail records out of use.

**If Netlify locks your account,** write to support@netlify.com from your business address and say that it is your own business website. Your email keeps working.

**Another host.** Any host that serves a folder of files will do, and moving means changing only the two website records. VentraIP has web hosting of its own, $5.50 a month on the first bill and then about $11, with one bill and an Australian phone line. There you unpack each new version by hand. Ask Claude for the steps before you order it, because one wrong choice empties the list of records.

**Visitors.** The pages set no cookies, have no forms and no visitor tracking, and load nothing from other websites. But like other web hosts, Netlify keeps a record of each visit: the internet address, the type of browser and the time, for up to 13 months. So never write that nothing is recorded. Ask your lawyer whether the site needs a line about it, and whether you need a longer privacy notice before you add an email list or visitor statistics or change the booking tools. The terms page says which details the booking tools hold.

**The word Claude.** Ask Anthropic whether a plain mention of Claude on the site is fine. Its guidelines allow use "only in materials we approve beforehand". The question is ready in [`sales/three-inquiries.md`](../sales/three-inquiries.md).

**Sources,** all read as search excerpts on 31 December 2026, because the pages did not open here: Netlify on [its prices](https://www.netlify.com/pricing/), [the badge](https://docs.netlify.com/manage/projects/powered-by-netlify-badge/), [its terms](https://www.netlify.com/legal/self-serve-subscription-agreement/), [the first upload](https://docs.netlify.com/start/new-netlify-experience/quickstart/), [who can see a new site](https://docs.netlify.com/manage/security/secure-access-to-sites/project-visibility/), [the two records](https://docs.netlify.com/manage/domains/configure-domains/configure-external-dns/), [the form with www](https://docs.netlify.com/manage/domains/manage-domains/manage-multiple-domains/), [new versions](https://docs.netlify.com/start/new-netlify-experience/manage-apps/) and [older ones](https://docs.netlify.com/deploy/manage-deploys/manage-deploys-overview/), and [its record of visits](https://www.netlify.com/pdf/netlify-dpa.pdf); VentraIP on [its web hosting](https://ventraip.com.au/web-hosting/business-hosting/) and [what empties the list](https://ventraip.com.au/support-centre/managing-your-domains-nameservers-dns-with-ventraip/). Netlify says that a business may [use its free plan](https://www.netlify.com/platform/). No such sentence was found for the Personal plan, and no rule against it either.

## Once a lawyer has answered

The lawyer reads four things: the terms in [`contracts/working-session-terms.md`](../contracts/working-session-terms.md), the policy template, the data promises and "Your booking details". The data promises are on the details page: in the rules, in the answers about customers' details, in the working session, and at the end of the audit and the rollout. The main page has a short form of them. They come from the price sheet, [`contracts/data-handling-statement.md`](../contracts/data-handling-statement.md), the "what to bring" note and the conversation guide. "Your booking details" is the text at the end of the terms page. It is a promise too, and it is not in the contract.

1. **The answers.** Put the lawyer's changes into the contract and into the pages, or ask Claude to.
2. **The terms.** Run `python3 tools/make_terms_page.py`. It copies the clauses to `session-terms/index.html`, without the notes for the lawyer and for you. Then fill in `abnName`, `abn`, `homeState` and `sessionTermsFrom`, and `bookingUrl` last.
3. **The policy template.** The Word file and the PDF in `files/` still say `[Your firm]` at the bottom. Run `bash content/free-files/build/final.sh`, which takes your name from the settings. Then set `policyTemplateReviewed` to `true`.
4. **The new file.** Run the check, make the ZIP file again and upload it in place of the old one. The button now opens your booking page, and the terms and the template are there. Then write to everyone who asked when sessions open, as the site promises.

Claude can do steps 1 to 3 and make the file.

## When something changes

After every change, make the ZIP file again. At Netlify, open your app, choose **New version** and drop the file there, not on the list of your apps, because that makes a second site. Choose **Publish** if it asks, and look at your web address. Netlify keeps older versions for 90 days, so you can go back.

| What changes | What to do |
|---|---|
| **Your first client has paid** | Change what is no longer true. In `index.html`: "I'm starting a practice that sets up" (once in the opening, and twice in the descriptions at the top of the file, which search engines and link previews show). In `details/index.html`: "I'm starting a practice that sets up" and the answer to "Have you done this before?". Search both files for "starting a practice", because the pages have curly apostrophes. Once you have counted something for a client, change "I have no results to show yet" in both files too. Then ask Claude to change the same sentences in the price sheet, `sales/`, `content/`, `CLAUDE.md` and near the top of `tools/check_website.py`, and to delete its rule about "I help". |
| **A price** | Follow the steps under ["Change a price"](#change-a-price). |
| **You register for GST** | Follow the steps under ["If you register for GST"](#if-you-register-for-gst). |
| **The session terms** | Change the contract, then run `python3 tools/make_terms_page.py`. The details page repeats the refund, the credit, changing or cancelling, recording and where data is stored. The main page repeats the refund and the credit. If one of these changed, ask Claude to change it in every document that has it, and near the top of `tools/check_website.py`. Run the check. |
| **The look** | The colours, the fonts and the buttons of all four pages are in `site.css`. The brand colour is dark yellow, `#DDB300`. It marks where a person decides or acts, and nothing else. Use it as a filled area with dark text on it, never for text on white, where it is too pale to read. What only one page needs is at the top of that page. The rules for the colour are in [`content/brand-colour.md`](../content/brand-colour.md). |
| **The top of the main page** | `share.png` is a picture of it, and it stands beside a link that someone shares. Ask Claude to make it again under the same name, 1200 by 630 pixels, with the sample-data line in it. |
| **What a step includes** | Change the page in `sales/` first, then `details/index.html` to match. The main page has one line about each step, so read that too. |
| **The practice data or a starter workflow** | The pictures on the main page show rows, drafts and counts from the practice lab. The check compares the counts. Ask Claude to compare the drafts too, and to take the [screens](#the-screens-in-the-pictures) and `share.png` again. |
| **An answer, a data promise or a scorecard question** | The site repeats answers from the [conversation guide](../sales/conversation-guide.md), promises from the [data-handling statement](../contracts/data-handling-statement.md) and the questions in the [scorecard file](../launch_kit/4-readiness-scorecard.md). If you change one of these, change the site to match. Then open the scorecard and use it once to its result: one missing comma or an extra quotation mark stops it. |
| **The policy template** | Rebuild it with `bash content/free-files/build/final.sh`. The same command refreshes the copies in `files/`. |
| **Your business name** | Register it with ASIC first. Then fill in `firmName` and run `bash content/free-files/build/final.sh`, so that the policy template shows it too. If your web address changes too, first do steps 5 and 6 of ["Put it online"](#put-it-online) for it, then make its ZIP file. Nothing else on the site needs to change. |

## The screens in the pictures

The main page shows 13 screens of real programs, four of them also in a phone version. That makes 17 files in the folder `screens/`. Claude set the programs up on 2 January 2027, filled them with the practice lab's data and put the drafts from the test of 30 December 2026 into them. Nothing in them comes from a real business or from an account of yours. The phone, the notes and the Monday report are drawn.

Three things differ from the practice lab. Two of the 14 messages came from Instagram, so they are on the drawn phone. The first post is shown as a website draft, because Meta wants to be asked first. That post has no title of its own, so its screen uses the newsletter's subject line.

| Screens | Program | What its maker asks for |
|---|---|---|
| **Mailbox:** `inbox`, `reply`, `drafts` | Roundcube Webmail 1.7.7 with its look "Elastic" | A credit and the same licence, CC BY-SA 3.0. Both are on the details page, under "About the pictures" |
| **CRM and email tool:** `quotes`, `quotes-all`, `news` | Odoo Community 18 | I found no rule about showing pictures of the program. Its name is a trade mark, so it only says what the program is |
| **Website:** `post` | WordPress 7.2 | Free software under the GPL. Its name may explain your service, but not suggest a link, and not in adverts such as Google Ads ([policy](https://wordpressfoundation.org/trademark-policy/), search excerpt) |
| **Spreadsheet:** `contacts`, `prices`, `said`, `log`, `emails`, `jobs` | Collabora Online Development Edition 26.04 | Its name may not suggest a link with the maker ([policy](https://www.collaboraonline.com/trademark-policy/), search excerpt). I found no rule about showing pictures of the program |

No maker's logo shows in any of them. If the screens have to be taken again, Claude has to set up the four programs first. Keep each file's name and size, and make `share.png` again too.

**Why not Gmail or Xero?** Most companies want to be asked before their screens stand on a business's website. These are their own rules, read on 2 January 2027, and not legal advice:

- **Microsoft allows it for Outlook, Excel and Teams, with conditions** ([its page](https://www.microsoft.com/en-us/legal/intellectualproperty/copyright/permissions), opened). Show the whole window with invented data, and change only its size. Leave out photos of people, other people's content, start-up screens and preview versions. Use the full name, such as "Microsoft Outlook", without a logo. Write "Used with permission from Microsoft." beside it, with the trade mark line that its page gives. It may not make the product look bad, so never use it as the messy "before". Such a screen stands by itself, not in a picture with a handle, which hides a part of it. Take it in an account that holds only the practice lab's data.
- **Ask in writing first:** [Google](https://partnermarketinghub.withgoogle.com/faq), [Xero](https://www.xero.com/au/legal/terms/), [MYOB](https://www.myob.com/au/legal/myob-business-terms), [Intuit](https://www.intuit.com/legal/permissions/) for QuickBooks and Mailchimp, [HubSpot](https://legal.hubspot.com/tm-usage-guidelines), [Meta](https://www.meta.com/brand/resources/meta/my-request/) for Facebook, Instagram and WhatsApp (all search excerpts), and [Anthropic](https://www.anthropic.com/legal/trademark-guidelines) for the Claude app (opened). For Google and Intuit this is the careful reading: both allow some screenshots that teach or illustrate something.
- **[LinkedIn](https://brand.linkedin.com/policies) generally says no,** except for an unaltered home, company or product page that teaches or illustrates something (search excerpt).

Read the company's page again before you show its program here or in a video. Naming a tool in words, such as "Outlook or Gmail", is a different matter, as long as nothing suggests that its maker supports you.

## Change a price

A price stands in many files, and these steps take the old one out of all of them. So start on the day the new price applies, not before. Give Claude the new amount and that date, and ask it to follow steps 1 to 5. Step 6 is yours, on the same day.

1. **The price sheet.** Start with [`launch_kit/2-price-sheet.md`](../launch_kit/2-price-sheet.md), because every other price is copied from it. Change the price in the table, under "Payment" and in the notes, which also give its total with GST. Change the month at the top too, if you have filled it in.
2. **The website.** Change every place in `index.html` and in `details/index.html` that shows the price, and the fee at the top of `session-terms/index.html`. On the main page, the session's price also stands in the heading at the end, in the refund and in the credit. Leave the amounts in the pictures alone: they are the invented sign maker's. On the details page, read the answer to "Have you done this before?". If it gives a reason for the price that is no longer true, it needs new words from you, here and in [`sales/conversation-guide.md`](../sales/conversation-guide.md).
3. **The settings.** Put the month when the new prices start in `pricesValidFrom`. If the session's fee changes and `sessionTermsFrom` has a date, put the new start date of the terms there. If it is empty, leave it empty. The terms page then says that the terms are not final, which is true until a lawyer has reviewed them.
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
