# Project context

This repository is the working folder for a new one-person business. The business sets up marketing and sales workflows inside small and mid-size businesses with Claude, and teaches what it learns on YouTube. Explain steps in plain language.

## The business in brief

- **Who it is for:** Australian businesses of 5 to 50 people. The founder chose Australia on 28 December 2026. On 30 December 2026 the founder moved the focus from bookkeeping and accounting firms to marketing and sales workflows for businesses in general. If the founder names an industry or another country, change the examples and check the rules again.
- **What it does:** it sets up the workflows and teaches the business's own people to run them. It is not a marketing agency.
- **Best first fit:** a business that wins its work through enquiries and quotes, has at least two people who answer them, and keeps a list of enquiries or quotes. Not a first fit: health, schools and childcare, finance, gambling, alcohol, and political or charity fundraising, because those have rules of their own that nobody here has checked.
- **The four jobs:** replies to new enquiries, follow-ups on open quotes, the newsletter and posts, and the Monday report.
- **Launch offers, in Australian dollars:** working session $300 (rising to $450 after five businesses), credited towards the audit; audit plus first workflow $3,900 (rising to $5,500 after five businesses); rollout $11,500 to $23,000; care plan $1,500 to $3,000 a month; team workshop $2,500 or $4,500. The founder chose these on 29 December 2026.
- **GST:** the founder is not registered (30 December 2026), so these are the full prices and no GST is added.
- **Stands on its own:** the business gets its own web address, website, mailbox and accounts, and shares none of them with any other business that the founder may have. Never name one here or on the website (founder's decision, 31 December 2026).
- **Web host:** the steps in `website/README.md` use Netlify's Personal plan, US$9 a month (31 December 2026). The founder has not opened an account, and nothing is online yet.
- **ABN:** the founder has an active one (31 December 2026). The web address, the contracts and Stripe need the name that stands on it. The number never goes into this repository while it is public.
- **Month-one targets:** 20 owner conversations, 5 paid working sessions, 4 videos.
- **Name:** not chosen. Use the placeholder `[Your firm]`. Until a name is chosen, the founder puts their own name in its place.

## Where things are

| Folder | Contents |
|---|---|
| `README.md` | Start here: the first two weeks |
| `reports/` | The strategy report, written for US accounting firms before the focus changed. A record |
| `research_notes/` | Research behind the report, and `Australian market and rules.md`. A record |
| `launch_kit/` | Audit outline, price sheet, AI policy template, scorecard questions, first 12 video topics, `product-facts.md` (facts about Claude) and `australian-facts.md` (rules, dates and market facts) |
| `sales/` | Outreach messages, conversation guide, business email guide, booking set-up guide, working-session run-sheet, "what to bring" note, the audit on one page, the first four emails (`three-inquiries.md`), pipeline template |
| `contracts/` | Drafts for a lawyer to review |
| `content/` | Positioning, brand colour, video scripts, LinkedIn copy, free downloads |
| `website/` | The public website: a short main page that shows four jobs before and after on screens of real programs with sample data, a details page with the steps, fees and rules, the session terms, the readiness scorecard, and copies of the free downloads. It can go online before a lawyer has answered: until `sessionTermsFrom` and `policyTemplateReviewed` are filled in, nobody can book, and the terms and the policy template stay back. Names, links and dates are in `website/site-settings.js` only, and the look is in `website/site.css` |
| `practice_lab/` | An invented sign maker's sample data, answer key, practice exercises and skill ZIP files |
| `.claude/skills/` | Four starter skills used in the practice lab and in client sessions |
| `tools/` | Scripts that write the Word copies in `sales/word/` and `contracts/word/`, `make_terms_page.py`, `check_website.py`, and `make_upload.py`, which makes the ZIP file for the web host |

## Rules that hold in every document

1. **Independent of Anthropic.** Never write "partner", "certified", "official" or "approved" about the business. Keep "Claude" and "Anthropic" out of business, product and channel names. Add "not affiliated with or endorsed by Anthropic" to public material.
2. **The business owns its accounts.** The client buys its own Claude seats and keeps its own lists, files, website and social media accounts. No reselling, no shared logins, one named person per seat. In a client's workspace, the client's own person operates while the founder guides.
3. **Workflows prepare, people approve.** Nothing sends, posts, spends, pays, changes a price or deletes without a person approving. A sentence in a skill such as "wait for my approval" is not a lock. Before the first live run, the tools that send, post, spend, share or delete are set to "Blocked" for the whole organisation: sending, replying, forwarding, automatic replies, calendar invitations (they email the guests), publishing and scheduling posts, and ad changes. The Owner of the workspace also switches off the settings that let Claude work in web pages where a person is signed in, because the blocks do not cover those. The client keeps the blocks on after the handover and checks them every quarter. A person sends the draft from their own mailbox. A person starts the Monday report. If it is ever scheduled, it only reads copies of the lists, because a scheduled run uses tools without asking first.
4. **Information that stays out in every case.** Passwords, door codes and one-time codes; card and bank account numbers; identity documents and tax file numbers; health and other sensitive information; details about children; staff and payroll records; bought or scraped contact lists; anything told to the business in confidence. In contracts and in the founder's own guides, add tax returns and other ATO records, and anything about a suspicious matter report. Nothing the founder and a client sign changes that list. Identifiable customer data never goes into the founder's own AI account.
5. **The business decides first.** Customers' details go into an AI tool, or in front of the founder, only after the business has checked its privacy policy and decided in writing which details may go in. The same decision covers what the founder sees on a shared screen, and the business checks it again once the job is chosen. Only the columns that the job needs go in. Until there is a decision, the work runs on sample data, or on records that nobody could link to a person. The business's own adviser supplies the words for its privacy policy and for the note beside its web form, never the founder.
6. **Not a lawyer, not an agency, not a tax agent.** The founder never says that a message, a claim, a review, a price or a list is lawful, and never writes a privacy policy. The founder does not run marketing or sales for a business. The founder is not a registered tax agent or BAS agent, and never lists tax, BAS or GST as a service.
7. **No promised results.** Never promise or hint at more sales, more enquiries, or time or money saved. Report what was counted. Never invent results, customer names or testimonials.
8. **Not professional advice.** Contracts and the policy template are drafts for a lawyer or compliance adviser. No business pays for a session until an Australian lawyer has reviewed the session terms, and no client gets a contract that still has a "Draft" line or a `[LAWYER]` note in it.
9. **Date the facts that change.** Plan prices, settings and skill names change often, and so do Australian rules. `launch_kit/product-facts.md` and `launch_kit/australian-facts.md` list each fact with its source and the date it was read, and say which ones were seen only as a search excerpt. Check a fact at the source before repeating it, and update the file.
10. **Every message needs a yes, or a good reason to believe there is one.** The Spam Act covers even one email or text, to a business too. This rule covers the founder's own outreach and every workflow built for a client. An enquiry or a purchase is not a yes to marketing. A follow-up is about that quote and nothing else. Every email and text says who sent it, how to reach them and how to stop, and a record is kept of who said yes, when and how. An email that asks for permission is itself marketing. Never buy, scrape or harvest a list. For customers who are households, a workflow drafts emails, not calls, until a lawyer has answered the question on uninvited sales. If a message does not show whether someone is a household, the workflow treats them as one. The founder writes only to people they know, to people who have said yes to hearing from them, or to a work address that a business has published for that role, about that role, and every message carries the founder's full name, ABN, contact details and a way to stop. No official page was found on LinkedIn messages or on a research request, so treat both as covered.
11. **Only true claims, with a source.** Beside every claim in a post, newsletter, reply or page stands its source, and a person checks it. Never write, change, hide or reward a review. A customer's name, words, photo or logo is published only after that customer has said yes in writing. No false deadline. A price that households may see is one total, with GST and every fee they cannot avoid. A picture made with AI never stands in for real work.
12. **Consumer law and GST.** Nothing may read as "no refunds" or limit a business's rights under the Australian Consumer Law. No surcharge for paying by card. The founder is not registered for GST, so an invoice says "invoice", never "tax invoice", and carries the GST line. If the founder registers, every price changes to its total with GST, and nothing says "plus GST".
13. **Stop, then tell the business.** If information that must stay out appears, or a customer's details that the written decision does not cover, the work stops, nothing is saved, and any recording that shows it is deleted. If the founder causes or learns of a data problem, the business hears about it within 24 hours.
14. **Nothing private in this repository.** It was public on GitHub on 27 December 2026. Keep real names, business names, conversation notes and client data out of it, and leave out where the founder lives and works.
15. **True on day one.** Until there is a first paying client, write "I'm starting a practice that sets up", not "I set up". Claim no experience, results or typical outcomes that do not exist yet.

## Wording to keep the same everywhere

Several documents repeat these lines. If one changes, change it in every file.

- **What the practice does:** "I'm starting a practice that sets up marketing and sales workflows inside Australian businesses of 5 to 50 people."
- **The idea:** "Claude prepares. Your people decide."
- **Not an agency:** "I do not run your marketing or your sales for you. I set up the workflows, and your own people run them."
- **The audit:** "your recurring marketing and sales work reviewed and measured, one workflow built around your own procedure and run by your team on live work, a one-page AI policy and a written roadmap". Do not write "in daily use".
- **Its length:** "three weeks, plus a follow-up measurement about 30 days later". Never call it the "second measurement".
- **Stopping the audit part-way:** the client may end it early in writing, with the notice in section 11.2 of the services agreement, and pays for the part done by then, "a third of the fee for each week". The founder refunds anything paid beyond that.
- **The session refund:** "If the workflow has not run on at least one example by the end of the session, tell me within seven days and I will refund the $300." Where the refund is explained in full, add: "This is in addition to your rights under the Australian Consumer Law."
- **The session credit:** "If you go on to the audit, the $300 comes off its price." It comes off the first half of the audit fee. Each audit takes one credit, each session fee counts once, and a refunded fee does not count. Where space is tight, use a shorter version that means the same, such as "credited towards the audit".
- **Moving or cancelling a session:** "You can move or cancel the session up to 24 hours before it starts, and a cancellation in that time is refunded in full. If you cancel later or do not attend, I will move the session once to a new time at no charge. I do not refund a change of mind after that point, because I will have prepared for your session and held the time."
- **Recording:** "I record only if you ask for it and everyone on the call has said yes."
- **Approval:** "Nothing I set up sends, posts, spends, changes a price or deletes without a person at your business approving."
- **How that is made sure:** "Before the first live run we block the tools that send, post, spend, share or delete. Claude writes the draft, and one of your people sends it."
- **The business decides first:** "Your customers' details go into an AI tool, or in front of me, only after your business has checked its privacy policy and decided in writing which details may go in." Then: "Until then we work on sample data, or on records that nobody could link to a person."
- **Way to stop, in every reply and follow-up email that a workflow drafts:** "If you would rather not get emails like this from us, just reply and say so." The newsletter has an unsubscribe link instead.
- **What stays out:** "Some information stays out in every case: passwords, door codes and one-time codes, card and bank account numbers, identity documents and tax file numbers, health and other sensitive information, details about children, staff and payroll records, bought or scraped contact lists, and anything told to you in confidence." Then: "Nothing we sign changes that list."
- **Not legal advice:** "I am not a lawyer. Your business decides who it may write to and what it may claim, and asks its own adviser when it is not sure."
- **Where the data is kept:** "Anthropic stores data from its Claude apps in the United States. It may process the data in other countries too. On [the date you checked] I found no setting that keeps it in Australia."
- **A record that nobody could link to a person:** "take out at least names, business names, addresses, phone numbers, email addresses, social media names, and quote, order and invoice numbers, in the file name and the header rows too". Add: "If in doubt, treat it as that customer's record." Never call such a record "safe" or "de-identified".
- **Anthropic's own plugin:** "Anthropic's Small Business plugin already does versions of these jobs, and Anthropic says it is available on every paid Claude plan. Try it first. What I add is a job that follows your own rules, is tested on your own past cases and is run by your own people."
- **It can be wrong:** "Claude drafts each claim with its source and takes each price from your price guide or your quote. It can still be wrong, so a person checks both."
- **What a workflow sorts:** "A workflow sorts enquiries, not people: it never scores, ranks or rejects anyone."
- **Results:** "I have no results to show yet, and I do not promise more sales. We count before and after, on your own work."
- **Prices:** "Prices in Australian dollars, valid from [month year]. I am not registered for GST, so no GST is added." The second sentence is the GST line. Once the founder has registered and every price has changed to its total with GST, it becomes "Prices include GST."
- **Independence:** "[Your firm] is independent and is not affiliated with or endorsed by Anthropic."
- **The research ask:** "I won't pitch you. If you want to know what I offer, ask and I'll tell you." Never combine it with an offer.
- **Names:** "services agreement", "statement of work", "AI acceptable-use policy", "working session", "kick-off", and "results call" for the meeting that ends the audit. Where it first appears, say what it is: "the results call, where I present the measurements, the policy and the roadmap".
- **Voice:** pages sent to a business use "I", not "we".

## Words

Write "business" for the founder's customer on public pages, "the Client" in contracts, "customer" for a person who buys from the business, and "enquiry" for a message from someone who may buy. "Firm" stays only in `[Your firm]`, in "law firm" and inside a quoted law. Do not write "SMB", "SME", "leads", "funnel", "AI-powered", "growth" or "automate your marketing".

## Writing style

Plain English and short sentences. Be specific and avoid hype. Use Australian spelling and no em dashes. Write dates as "29 December 2026" and "Wednesday 9 December". A plain "$" means Australian dollars; write "US$" for Anthropic's own US prices. Paper is A4. Put anything the founder must fill in inside `[square brackets]`. Put notes meant only for the founder at the end of a file, under the heading "Notes for you (delete before sending)".

## Brand colour

Dark yellow, `#DDB300`, chosen by the founder on 29 December 2026. It goes with charcoal `#1D1E21`, ink `#18191B`, greys and white: no green, no blue, no gold effects. Use it as a solid block behind near-black text or as one thick line, never as text on white. On the website it marks only the places where a person decides or acts. The screens of real programs in its pictures keep their own colours. The codes and the rules are in `content/brand-colour.md`.

## When a source file changes

- After changing a page in `sales/`, `contracts/` or the price sheet, run `python3 tools/make_word_copies.py`.
- After changing `contracts/working-session-terms.md`, also run `python3 tools/make_terms_page.py`, which copies the terms to the website.
- After changing a `SKILL.md`, run `python3 practice_lab/make_skill_zips.py`, and rerun the matching exercise against the answer key.
- After changing the policy template, run `bash content/free-files/build/final.sh`. It also refreshes the copies in `website/files/`.
- The website repeats the prices, the wording listed above and the working-session and audit pages in `sales/`. After changing any of these, change `website/index.html` and `website/details/index.html` to match and run `python3 tools/check_website.py`.
- The website that is online does not change with this folder. After a change, run `python3 tools/make_upload.py www.[web address]` and give the founder the new ZIP file to upload. If the top of `website/index.html` changes, make `website/share.png` again too: it is a picture of that part, 1200 by 630 pixels, with the sample-data line in it.
- The pictures on `website/index.html` show the results of the practice lab. If a count in the answer key changes, the pictures must change too. Their screens, in `website/screens/`, are real programs with the practice lab's data. Never show a screen with real data, with a private name or address, or from a client's account. Before you show another company's program, read "The screens in the pictures" in `website/README.md`: most companies want to be asked first.
- Change the sample data only through `practice_lab/generate_sample_data.py`.

## The founder's connected accounts

Do not send email, post, charge, or change anything in a connected account unless the founder asks for that action in the current session.
