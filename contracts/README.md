# Contract drafts

These are starting drafts for an Australian lawyer to review. They are not legal advice, and they were not written by a lawyer. Do not send or sign any of them until a lawyer has reviewed them.

| File | What it is | When you use it |
|---|---|---|
| [`services-agreement.md`](services-agreement.md) | The standing terms between you and a firm | Signed once for each firm, before the first project |
| [`audit-statement-of-work.md`](audit-statement-of-work.md) | Scope, dates and fee for one audit | One for each project |
| [`working-session-terms.md`](working-session-terms.md) | Short terms for the $300 session | Accepted at booking, by ticking a box or replying "I agree" |
| [`data-handling-statement.md`](data-handling-statement.md) | One page on how you handle client data, which a firm can show to its own adviser | Sent to any firm that asks about data |

Word copies for your lawyer are in [`word/`](word/).

## How they fit together

The services agreement holds the terms that do not change from project to project. Each project then gets a short statement of work. Only the audit has one so far, so ask the lawyer for the others before you quote a rollout, a care plan or a workshop. The working session has its own terms, so that a $300 purchase does not need a full contract. All of them say "I" and "you", because the firm has clients of its own and "the client" could mean either.

## What the drafts are built to do

1. **Say whose account the work runs on.** The firm buys and holds its own Claude subscription. You do not resell it.
2. **Ask the firm's clients first.** "A client's records go into an AI tool, or in front of me, only after that client has agreed." [The Tax Practitioners Board's guidance of 22 July 2026](https://www.tpb.gov.au/tpbgs-552026-use-artificial-intelligence-and-code-professional-conduct) says tax practitioners must get each client's permission before they pass client information to a third party, which can include entering it into an AI tool. You are likely to be a third party too, so the client's yes must cover you as well.
3. **Keep the same information out in every case.** Nothing anyone signs changes the list in section 5.3 of the services agreement.
4. **Describe AI output honestly.** It can be wrong, and a qualified person at the firm checks it before use.
5. **Keep professional judgement with the firm.** You do not give accounting, tax or legal advice. The firm's registered agent decides every tax and GST rule.
6. **Limit liability without taking away rights.** The cap is the fee for the project. It cannot touch rights under the Australian Consumer Law, which protects a business that [pays less than $100,000](https://business.gov.au/legal/fair-trading/australian-consumer-law-and-your-business) for a service.
7. **Tie the final payment to a handover.** Everything built stays in the firm's accounts, and your access is removed.

## How to use them with a lawyer

1. **Ask for the short documents first.** You need the session terms before your first paid session. Ask about the policy template at the same time, because you start to give it away in your first weeks. Ask for a fixed fee and a date. The email in [`sales/three-inquiries.md`](../sales/three-inquiries.md) does this.
2. **Send the Word copies.** Every point to decide is marked `[LAWYER]`.
3. **Ask the questions below.** They are in order of importance, so start at the top.
4. **Put the answers in the files here,** then run `python3 tools/make_word_copies.py`. If the session terms changed, also run `python3 tools/make_terms_page.py`, which updates the copy on the website.

## Questions for your lawyer, most important first

1. **The refund promise.** Is the $300 refund a "warranty against defects"? Is the 30-day promise in section 9.2 of the services agreement one? Such a promise needs [set wording](https://classic.austlii.edu.au/au/legis/cth/consol_reg/cacr2010374/s90.html) and your contact details in the document itself.
2. **Consumer guarantees and the cap.** Do the limits follow section 64A of the Australian Consumer Law? What should you offer a firm that says the cap is too low for its clients' data?
3. **Unfair contract terms.** The [rules](https://www.accc.gov.au/business/selling-products-and-services/contracts) protect a business with fewer than 100 employees. Which terms still lean your way? Is it fair to keep the $300 after a late cancellation if you offer one new time?
4. **The tax agent line.** Does building a workflow on GST rules that the firm's registered agent wrote down stay outside tax agent services and [BAS services](https://www.tpb.gov.au/bas-services)?
5. **Records from the ATO.** May a registered agent put records from the ATO's portal into an AI tool? See section 355-155 of Schedule 1 to the Taxation Administration Act 1953. The drafts keep these records out in every case.
6. **Privacy and overseas storage.** Section 5.2 of the services agreement promises to act as if the Australian Privacy Principles applied. What does that ask of you, such as a written privacy policy? The other pages do not make the promise yet. What must you and the firm do about data that Anthropic stores in the United States and may process in other countries?
7. **Recording across states.** Is a yes from everyone on the call enough in every state and territory, including for transcripts and AI note-takers?
8. **Copyright.** Does the written assignment on payment work for files that do not exist yet, and for material made with AI?
9. **The care plan from 1 July 2027.** New [rules for subscription contracts](https://hallandwilcox.com.au/news/new-consumer-law-reforms-for-unfair-trading-practices-pricing-and-subscription-contracts/) start that day. Does a month-by-month plan count, and what would you have to state and send?
10. **The tick box.** Is ticking a box at booking enough to accept the session terms, and what record should you keep?

The smaller questions are marked in the drafts: indemnities, insurance, an end date for the $300 credit, what a project that ends early costs, late-payment interest and super.

The links were read on 29 December 2026. Only the business.gov.au page could be opened. The others were read as search excerpts, so ask your lawyer to check them at the source.

## Before you send one

- [ ] Reviewed by your lawyer
- [ ] You are sending the Word copy from [`word/`](word/), saved under a new name, not the file in this folder
- [ ] Every `[bracket]` filled in, and every `[LAWYER]` note and every line at the top meant for the lawyer removed
- [ ] Your legal name and ABN match ABN Lookup, and any trading name is a registered business name
- [ ] The GST line is right, and your invoices say "tax invoice" only if you are registered for GST
- [ ] The insurance section is true, or taken out
- [ ] Prices and payment terms match `launch_kit/2-price-sheet.md`
- [ ] `[Your firm]` replaced with your business name, or with your own name until you have one
