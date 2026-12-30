# Contract drafts

These are starting drafts for an Australian lawyer to review. They are not legal advice, and they were not written by a lawyer. Do not send or sign any of them until a lawyer has reviewed them.

| File | What it is | When you use it |
|---|---|---|
| [`services-agreement.md`](services-agreement.md) | The standing terms between you and a client | Signed once for each client, before the first project |
| [`audit-statement-of-work.md`](audit-statement-of-work.md) | Scope, dates and fee for one audit | One for each project |
| [`working-session-terms.md`](working-session-terms.md) | Short terms for the $300 session | Accepted at booking, by ticking a box or replying "I agree" |
| [`data-handling-statement.md`](data-handling-statement.md) | One page on how you handle a client's data, which the business can show to its own adviser | Sent to any business that asks about data |

Word copies for your lawyer are in [`word/`](word/).

## How they fit together

The services agreement holds the terms that do not change from project to project. Each project then gets a short statement of work. Only the audit has one so far, so ask the lawyer for the others before you quote a rollout, a care plan or a workshop. The working session has its own terms, so that a $300 purchase does not need a full contract. The contracts say "I" and "the Client", because a client has customers of its own. The session terms say "you" and "your business", because people read them on the website before they book.

## What the drafts are built to do

1. **Say whose accounts the work runs on.** The Client buys and holds its own Claude subscription, and keeps its own mailboxes, lists and website. You do not resell anything.
2. **Let the Client decide first.** It checks its privacy policy and decides in writing which customers' details may go into an AI tool, or in front of you. The government's page says that the policy should cover what a business uses personal information for, ["including AI and automated decision-making"](https://business.gov.au/online-and-digital/cyber-security/protect-your-customers-information).
3. **Keep the same information out in every case.** Nothing anyone signs changes the list in section 5.3 of the services agreement.
4. **Describe AI output honestly.** It can be wrong, so a person at the Client checks and approves every message, claim, price and list. The tools that send, post, spend, share or delete are blocked before the first live run.
5. **Leave the decisions with the Client.** It decides who it may write to and what it may claim, with its own adviser. You give no legal advice, and you do not run its marketing or its sales. What the law makes your responsibility stays yours.
6. **Limit liability without taking away rights.** The cap is the fee for the project. It cannot touch rights under the Australian Consumer Law, which protects a business that [pays less than $100,000](https://business.gov.au/legal/fair-trading/australian-consumer-law-and-your-business) for a service.
7. **Tie the final payment to a handover.** Everything built stays in the Client's accounts, and your access is removed.

## How to use them with a lawyer

1. **Ask for the short documents first.** You need the session terms before your first paid session. Ask about the policy template at the same time, because you start to give it away in your first weeks. Ask for a fixed fee and a date. The email in [`sales/three-inquiries.md`](../sales/three-inquiries.md) does this.
2. **Send the Word copies.** Every point to decide is marked `[LAWYER]`.
3. **Ask the questions below.** They are in order of importance, so start at the top.
4. **Put the answers in the files here,** then run `python3 tools/make_word_copies.py`. If the session terms changed, also run `python3 tools/make_terms_page.py`, which updates the copy on the website.

## Questions for your lawyer, most important first

1. **The refund promise.** Is the $300 refund a "warranty against defects"? Is the 30-day promise in section 9.2 of the services agreement one? Such a promise needs [set wording](https://classic.austlii.edu.au/au/legis/cth/consol_reg/cacr2010374/s90.html) and your contact details in the document itself.
2. **Consumer guarantees and the cap.** Do the limits follow section 64A of the Australian Consumer Law? What should you offer a client that says the cap is too low for its customers' details? Which losses does "indirect or consequential" in section 10.3 leave out, in plain words?
3. **Unfair contract terms.** The [rules](https://www.accc.gov.au/business/selling-products-and-services/contracts) protect a business with fewer than 100 employees. Which terms still lean your way? Is it fair to keep the $300 after a late cancellation if you offer one new time?
4. **Messages about a quote.** A workflow drafts up to three emails about a quote that a customer asked for, and the business sends them. Do they need the customer's consent under the Spam Act? No ACMA statement about following up a quote was found. Does a reply on social media need a way to stop too? Can the Act reach you, for causing a message to be sent?
5. **Calls and visits after a quote.** If a household asks for a quote and the business later phones or visits to close the deal, consumer law can treat it as an [uninvited sale](https://www.nsw.gov.au/legal-and-justice/consumer-rights-and-protection/guarantees-contracts-and-warranties/unsolicited-consumer-agreements): a written agreement, 10 business days to cancel, and no work or payment in that time. Does an email or a text count too? Do the rules reach your own sales calls? Until you know, workflows draft emails for households, not calls.
6. **Privacy and overseas storage.** May you rely on the Client's decision (section 5.4) for what you see on a shared screen, or must its customers be told about you too? May their details go into the week 2 tests, or into a working session, before the privacy policy and the note name the AI tool? Section 5.2 promises to act as if the Australian Privacy Principles applied, and no other page makes that promise yet. What does it ask of you, such as a written privacy policy? What must you and the Client do about data that Anthropic stores in the United States and may process in [other countries](https://www.oaic.gov.au/privacy/australian-privacy-principles/australian-privacy-principles-guidelines/chapter-8-app-8-cross-border-disclosure-of-personal-information)?
7. **Customers in marketing.** What must a customer's written yes say before their name, words, photo or logo appears in a newsletter or a post, and what if they take it back? Since 10 June 2025 a person can [sue over a serious invasion of privacy](https://www.oaic.gov.au/privacy/your-privacy-rights/more-privacy-rights/statutory-tort-for-serious-invasions-of-privacy).
8. **Recording across states.** Is a yes from everyone on the call enough in every state and territory, including for transcripts and AI note-takers?
9. **Copyright, and texts that AI drafted.** Does the written assignment on payment work for files that do not exist yet? Who owns a message or a post that AI drafted and a person edited, and can the Client stop others from copying it?
10. **The care plan from 1 July 2027.** A law against unfair trading practices, Act No. 64 of 2026, starts that day, and its [subscription rules](https://hallandwilcox.com.au/news/new-consumer-law-reforms-for-unfair-trading-practices-pricing-and-subscription-contracts/) protect small businesses too. Does a month-by-month plan count, and what would you have to state and send?
11. **The tick box.** Is ticking a box at booking enough to accept the session terms, and what record should you keep?

The email also asks about giving away the policy template, and about being a sole trader or a company. The smaller questions are marked in the drafts: indemnities, insurance, a complaint about a drafted message, an end date for the $300 credit, what a project that ends early costs, late-payment interest and super.

The links were read on 29 and 30 December 2026. Only the business.gov.au pages could be opened. The others were read as search excerpts, so ask your lawyer to check them at the source.

## Before you send one

- [ ] Reviewed by your lawyer
- [ ] You are sending the Word copy from [`word/`](word/), saved under a new name, not the file in this folder
- [ ] Every `[bracket]` filled in, and every `[LAWYER]` note and every line at the top meant for the lawyer removed
- [ ] Your legal name and ABN match ABN Lookup, and any trading name is a registered business name
- [ ] You are still not registered for GST, and your invoices say "invoice", never "tax invoice". If you have registered, follow "If you register for GST" in `website/README.md` first
- [ ] The insurance section is true, or taken out
- [ ] Prices and payment terms match `launch_kit/2-price-sheet.md`
- [ ] `[Your firm]` replaced with your business name, or with your own name until you have one
