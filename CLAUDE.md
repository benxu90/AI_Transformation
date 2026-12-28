# Project context

This repository is the working folder for a new one-person business. The business helps small firms adopt Claude and teaches what it learns on YouTube. Explain steps in plain language.

## The business in brief

- **First industry:** bookkeeping and accounting firms of 10 to 50 people in the US. This is the strategy report's default. If the founder names a different industry, retarget the examples.
- **Launch offers:** working session $200, credited toward the audit; audit plus first workflow $2,500 (rising to $3,500 after five deliveries); rollout $7,500 to $15,000; care plan $1,500 to $3,000 a month; team workshop $2,500 or $4,500.
- **Month-one targets:** 20 owner conversations, 5 paid working sessions, 4 videos.
- **Name:** not chosen. Use the placeholder `[Your firm]`. Until a name is chosen, the founder puts their own name in its place.

## Where things are

| Folder | Contents |
|---|---|
| `README.md` | Start here: the first two weeks |
| `reports/` | The strategy report |
| `research_notes/` | Research behind the report |
| `launch_kit/` | Audit outline, price sheet, AI policy template, scorecard questions, first 12 video topics, and `product-facts.md` |
| `sales/` | Outreach messages, conversation guide, working-session run-sheet, "what to bring" note, the audit on one page, first-week inquiries, pipeline template |
| `contracts/` | Drafts for attorney review |
| `content/` | Positioning, video scripts, LinkedIn copy, free downloads |
| `website/` | The public website: the page that explains the process and prices, the readiness scorecard, and copies of the free downloads. Names, links and dates are in `website/site-settings.js` only |
| `practice_lab/` | Fictional sample data, answer key, practice exercises and skill ZIP files |
| `.claude/skills/` | Four starter skills used in the practice lab and in client sessions |
| `tools/` | Scripts that write the Word copies in `sales/word/` and `contracts/word/`, and `check_website.py` |

## Rules that hold in every document

1. **Independent of Anthropic.** Never write "partner", "certified", "official" or "approved" about the business. Keep "Claude" and "Anthropic" out of business, product and channel names. Add "not affiliated with or endorsed by Anthropic" to public material.
2. **The client owns its accounts.** The client buys its own Claude seats. No reselling, no shared logins, one named person per seat. In a client's workspace, the client's own person operates while the founder guides.
3. **Workflows prepare, people approve.** Nothing sends, pays, posts, files or deletes without a person approving. Scheduled tasks are for reports only.
4. **Off-limits data.** Tax-return information, Social Security numbers and other government identifiers, full bank account and card numbers, payroll records with personal identifiers, health information, and passwords stay out. The only override is a signed statement of work. Health information has no override on a Team plan. Identifiable client data never goes into the founder's own AI account.
5. **No promised results.** Never promise time or money saved. Report what was measured. Never invent results, client names or testimonials.
6. **Not professional advice.** Contracts and the policy template are drafts for an attorney or compliance adviser.
7. **Date product facts.** Plan prices, settings and skill names change often. `launch_kit/product-facts.md` lists each fact with its source and the date it was read. Check a fact at the source before repeating it, and update that file. Most market figures in the research came from search excerpts that were not verified at source.
8. **Nothing private in this repository.** It was public on GitHub on December 27, 2026. Keep real names, firm names, conversation notes and client data out of it.
9. **True on day one.** Until there is a first paying client, write "I'm starting a practice that helps", not "I help". Claim no experience, results or typical outcomes that do not exist yet.

## Wording to keep the same everywhere

Several documents repeat these lines. If one changes, change it in every file.

- **The audit:** "your recurring work reviewed and measured, one workflow built around your own procedure and run by your team on live work, a one-page AI policy and a written roadmap". Do not write "in daily use".
- **Its length:** "three weeks, plus a follow-up measurement about 30 days later".
- **The session refund:** "If the workflow has not run on at least one example by the end of the session, tell me within seven days and I will refund the $200."
- **The session credit:** "If you go on to the audit, the $200 comes off its price." It comes off the first half of the audit fee. Each audit takes one credit, each session fee counts once, and a refunded fee does not count. Where space is tight, use a shorter version that means the same.
- **Independence:** "[Your firm] is independent and is not affiliated with or endorsed by Anthropic."
- **The research ask:** "I won't pitch you. If you want to know what I offer, ask and I'll tell you." Never combine it with an offer.
- **Names:** "services agreement", "statement of work", "AI acceptable-use policy", "working session".
- **Voice:** pages sent to a firm use "I", not "we".

## Writing style

Plain English and short sentences. Be specific and avoid hype. Use US spelling and no em dashes. Put anything the founder must fill in inside `[square brackets]`. Put notes meant only for the founder at the end of a file, under the heading "Notes for you (delete before sending)".

## When a source file changes

- After changing a page in `sales/`, `contracts/` or the price sheet, run `python3 tools/make_word_copies.py`.
- After changing a `SKILL.md`, run `python3 practice_lab/make_skill_zips.py`, and rerun the matching exercise against the answer key.
- After changing the policy template, run `bash content/free-files/build/final.sh`. It also refreshes the copies in `website/files/`.
- The website repeats the prices, the wording listed above and the working-session and audit pages in `sales/`. After changing any of these, change `website/index.html` to match and run `python3 tools/check_website.py`.
- Change the sample data only through `practice_lab/generate_sample_data.py`.

## The founder's connected accounts

Do not send email, post, charge, or change anything in a connected account unless the founder asks for that action in the current session.
