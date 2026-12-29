# Project context

This repository is the working folder for a new one-person business. The business helps small firms adopt Claude and teaches what it learns on YouTube. Explain steps in plain language.

## The business in brief

- **First industry:** Australian bookkeeping and accounting firms of 5 to 50 people. The founder chose Australia on 28 December 2026. The strategy report and the older research notes are about US firms and are kept as a record. If the founder names a different industry or country, change the examples and check the rules again.
- **Launch offers, in Australian dollars:** working session $200, credited towards the audit; audit plus first workflow $2,500 (rising to $3,500 after five deliveries); rollout $7,500 to $15,000; care plan $1,500 to $3,000 a month; team workshop $2,500 or $4,500.
- **Month-one targets:** 20 owner conversations, 5 paid working sessions, 4 videos.
- **Name:** not chosen. Use the placeholder `[Your firm]`. Until a name is chosen, the founder puts their own name in its place.

## Where things are

| Folder | Contents |
|---|---|
| `README.md` | Start here: the first two weeks |
| `reports/` | The strategy report, written for the US market |
| `research_notes/` | Research behind the report, and `Australian market and rules.md` |
| `launch_kit/` | Audit outline, price sheet, AI policy template, scorecard questions, first 12 video topics, `product-facts.md` (facts about Claude) and `australian-facts.md` (rules, dates and market facts) |
| `sales/` | Outreach messages, conversation guide, booking set-up guide, working-session run-sheet, "what to bring" note, the audit on one page, the first four emails (`three-inquiries.md`), pipeline template |
| `contracts/` | Drafts for a lawyer to review |
| `content/` | Positioning, brand colour, video scripts, LinkedIn copy, free downloads |
| `website/` | The public website: the page that explains the process and prices, the session terms, the readiness scorecard, and copies of the free downloads. Names, links and dates are in `website/site-settings.js` only, and the look is in `website/site.css` |
| `website_second_design/` | The same three pages with the same words in a second look: charcoal, white and dark yellow. It waits for the founder's choice. See "Two looks for the website" |
| `practice_lab/` | Fictional sample data, answer key, practice exercises and skill ZIP files |
| `.claude/skills/` | Four starter skills used in the practice lab and in client sessions |
| `tools/` | Scripts that write the Word copies in `sales/word/` and `contracts/word/`, `make_terms_page.py`, and `check_website.py` |

## Rules that hold in every document

1. **Independent of Anthropic.** Never write "partner", "certified", "official" or "approved" about the business. Keep "Claude" and "Anthropic" out of business, product and channel names. Add "not affiliated with or endorsed by Anthropic" to public material.
2. **The client owns its accounts.** The client buys its own Claude seats. No reselling, no shared logins, one named person per seat. In a client's workspace, the client's own person operates while the founder guides.
3. **Workflows prepare, people approve.** Nothing sends, pays, posts, lodges or deletes without a person approving. Scheduled tasks are for reports only.
4. **Information that stays out in every case.** Tax file numbers; identity documents and their numbers; tax returns and other ATO records; full bank account and card numbers; payroll files with personal details; health information; passwords, one-time codes, and myID or ATO logins; anything about a suspicious matter report. Nothing the founder and a client sign changes that list. Identifiable client data never goes into the founder's own AI account.
5. **A firm's clients agree first.** A client's records go into an AI tool, or in front of the founder, only after that client has agreed. Until then the work runs on sample data, or on records that nobody could link to a client. The firm's own adviser or professional body supplies the words for its engagement letter, never the founder.
6. **Not a tax agent.** The founder is not a registered tax agent or BAS agent. Never choose GST or tax codes, never say how a tax rule applies to a firm or its client, never prepare or lodge a BAS or a return, and never list tax, BAS or GST as a service. A workflow uses only the tax rules that the firm's registered agent has written down. No AI tool operates the ATO's portals.
7. **No promised results.** Never promise time or money saved. Report what was measured. Never invent results, client names or testimonials.
8. **Not professional advice.** Contracts and the policy template are drafts for a lawyer or compliance adviser. No firm pays for a session until an Australian lawyer has reviewed the session terms, and no firm gets a contract that still has a "Draft" line or a `[LAWYER]` note in it.
9. **Date the facts that change.** Plan prices, settings and skill names change often, and so do Australian rules. `launch_kit/product-facts.md` and `launch_kit/australian-facts.md` list each fact with its source and the date it was read, and say which ones were seen only as a search excerpt. Check a fact at the source before repeating it, and update the file.
10. **Messages need a reason to believe the person agrees.** The Spam Act covers even one email or text. No official page was found on LinkedIn messages or on a research request, so treat both as covered. Write to people the founder knows, or to a work address that a firm has published for that role, about that role. Every message carries the founder's full name, ABN, contact details and a way to stop. Never buy or scrape a list.
11. **Consumer law and GST.** Nothing may read as "no refunds" or limit a firm's rights under the Australian Consumer Law. No surcharge for paying by card. Write "tax invoice" only if the founder is registered for GST. Then every price changes to its total with GST, and nothing says "plus GST".
12. **Stop, then tell the firm.** If information that must stay out appears, or a record of a client who has not agreed, the work stops, nothing is saved, and any recording that shows it is deleted. If the founder causes or learns of a data problem, the firm hears about it within 24 hours.
13. **Nothing private in this repository.** It was public on GitHub on 27 December 2026. Keep real names, firm names, conversation notes and client data out of it, and leave out where the founder lives and works.
14. **True on day one.** Until there is a first paying client, write "I'm starting a practice that helps", not "I help". Claim no experience, results or typical outcomes that do not exist yet.

## Wording to keep the same everywhere

Several documents repeat these lines. If one changes, change it in every file.

- **The audit:** "your recurring work reviewed and measured, one workflow built around your own procedure and run by your team on live work, a one-page AI policy and a written roadmap". Do not write "in daily use".
- **Its length:** "three weeks, plus a follow-up measurement about 30 days later".
- **The session refund:** "If the workflow has not run on at least one example by the end of the session, tell me within seven days and I will refund the $200." Where the refund is explained in full, add: "This is in addition to your rights under the Australian Consumer Law."
- **The session credit:** "If you go on to the audit, the $200 comes off its price." It comes off the first half of the audit fee. Each audit takes one credit, each session fee counts once, and a refunded fee does not count. Where space is tight, use a shorter version that means the same, such as "credited towards the audit".
- **Moving or cancelling a session:** "You can move or cancel the session up to 24 hours before it starts, and a cancellation in that time is refunded in full. If you cancel later or do not attend, I will move the session once to a new time at no charge. I do not refund a change of mind after that point, because I will have prepared for your session and held the time."
- **Recording:** "I record only if you ask for it and everyone on the call has said yes."
- **Clients agree first:** "A client's records go into an AI tool, or in front of me, only after that client has agreed."
- **Tax and GST:** "I am not a registered tax agent or BAS agent. Your firm's registered agent decides every tax and GST rule and checks the work."
- **Where the data is kept:** "Anthropic stores data from its Claude apps in the United States. It may process the data in other countries too. On [the date you checked] I found no setting that keeps it in Australia."
- **A record that nobody could link to a client:** "take out at least names, ABNs, ACNs, trading names, addresses, phone numbers, email addresses and account numbers, in the file name and the header rows too". Add: "If in doubt, treat it as that client's record." Never call such a record "safe" or "de-identified".
- **Prices:** "Prices in Australian dollars, valid from [month year]. [GST line]". The GST line is "I am not registered for GST, so no GST is added." or, once registered and once every price has changed to its total with GST, "Prices include GST."
- **Independence:** "[Your firm] is independent and is not affiliated with or endorsed by Anthropic."
- **The research ask:** "I won't pitch you. If you want to know what I offer, ask and I'll tell you." Never combine it with an offer.
- **Names:** "services agreement", "statement of work", "AI acceptable-use policy", "working session", "kick-off", and "results call" for the meeting that ends the audit. Where it first appears, say what it is: "the results call, where I present the measurements, the policy and the roadmap".
- **Voice:** pages sent to a firm use "I", not "we".

## Writing style

Plain English and short sentences. Be specific and avoid hype. Use Australian spelling and no em dashes. Write dates as "29 December 2026" and "Wednesday 9 December". A plain "$" means Australian dollars; write "US$" for Anthropic's own US prices. Paper is A4. Put anything the founder must fill in inside `[square brackets]`. Put notes meant only for the founder at the end of a file, under the heading "Notes for you (delete before sending)".

## Brand colour

Dark yellow, `#DDB300`, chosen by the founder on 29 December 2026. It goes with charcoal `#1D1E21`, ink `#18191B`, greys and white: no green, no blue, no gold effects. Use it as a solid block behind near-black text or as one thick line, never as text on white. On the website it marks only the places where a person decides or acts. The codes and the rules are in `content/brand-colour.md`.

## Two looks for the website

`website/` is the first design, green and yellow. `website_second_design/` is the second one, in the brand colour. Until the founder chooses, change words in both, and check the second one with `python3 tools/check_website.py website_second_design`. If the founder chooses the second one, copy its files over `website/`, keep the filled-in `site-settings.js` if there is one, delete `website_second_design/` and this section, and run the scripts and the check below.

## When a source file changes

- After changing a page in `sales/`, `contracts/` or the price sheet, run `python3 tools/make_word_copies.py`.
- After changing `contracts/working-session-terms.md`, also run `python3 tools/make_terms_page.py`, which copies the terms to the website.
- After changing a `SKILL.md`, run `python3 practice_lab/make_skill_zips.py`, and rerun the matching exercise against the answer key.
- After changing the policy template, run `bash content/free-files/build/final.sh`. It also refreshes the copies in `website/files/`.
- The website repeats the prices, the wording listed above and the working-session and audit pages in `sales/`. After changing any of these, change `website/index.html` to match and run `python3 tools/check_website.py`.
- Change the sample data only through `practice_lab/generate_sample_data.py`.

## The founder's connected accounts

Do not send email, post, charge, or change anything in a connected account unless the founder asks for that action in the current session.
