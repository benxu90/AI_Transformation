# Working session terms

*Draft for a lawyer to review. Not legal advice. Do not use before an Australian lawyer has reviewed it.*

These terms apply when your firm books a working session with [Your full name], ABN [number], [email] ("I", "me"). You accept them by ticking the box when you book, or by replying "I agree" to the booking email. `[LAWYER: whether a business address and a phone number must be here too]`

**1. What you get.** A 90-minute video session in which we build one workflow on a piece of your recurring work. Within two business days you receive the workflow file and a one-page summary, and the recording if you asked for one.

**2. Your account and your data.** The session runs in your firm's own AI account, operated by your own staff. If you have no account, or cannot share examples, I share my screen and we build on sample data instead.

Use only sample data, records that nobody could link to a client, or records of a client who has agreed in writing that your firm may use AI tools on their information and that I may see it. On a personal plan, use only sample data or records that nobody could link to a client.

Anthropic stores data from its Claude apps in the United States. It may process the data in other countries too.

Some information stays out in every case: tax file numbers, identity documents and their numbers, tax returns and ATO records, full bank account and card numbers, payroll files with personal details, health information, passwords, one-time codes, myID or ATO logins, and anything about a suspicious matter report.

If any of it appears, or a record of a client who has not agreed, I stop, tell you, save nothing and delete any recording that shows it.

**3. Confidentiality.** I keep what I see and hear in the session confidential and use it only to deliver the session. I may reuse general knowledge and techniques, but never your data or your confidential information. If I cause or learn of a problem with your data, I tell you within 24 hours of learning of it. Within [30] days after I send you the finished files, I delete the information you gave me for the session and keep only my own business records. `[LAWYER]`

**4. Recording.** I record only if you ask for it and everyone on the call has said yes. I send the recording only to your firm. I will not publish it or share it with anyone else unless your firm approves in writing and everyone in it agrees. I delete my copies, including the one the video service keeps, within [30] days after sending it to you. `[LAWYER: recording laws differ between states and territories]`

**5. AI output.** AI output can be wrong. A qualified person at your firm must review anything the workflow produces before it is used. The session is not accounting, tax or legal advice, and I make no promise that it will save time or money.

**6. Tax and GST.** I am not a registered tax agent or BAS agent. Your firm's registered agent decides every tax and GST rule and checks the work.

**7. Fee and changes.** The fee is $300 in Australian dollars, paid when you book. [GST line] You can move or cancel the session up to 24 hours before it starts, and a cancellation in that time is refunded in full. If you cancel later or do not attend, I will move the session once to a new time at no charge. I do not refund a change of mind after that point, because I will have prepared for your session and held the time. If I have to cancel, you choose a new time or a full refund. `[LAWYER]`

**8. Refund.** *[Optional]* If the workflow has not run on at least one example by the end of the session, tell me within seven days and I will refund the $300. This is in addition to your rights under the Australian Consumer Law. `[LAWYER: whether this promise is a "warranty against defects" that needs set wording]`

**9. Credit towards the audit.** If your firm later signs a statement of work for my audit, the $300 you paid for this session comes off the audit's price. Each audit takes one credit, each session fee counts once, and a fee I have refunded does not count. `[LAWYER: whether to set an end date]`

**10. What is yours.** You own the workflow file and the summary produced for you in the session, and I assign the copyright in them to your firm once the fee is paid. They are built on my general methods and templates, which remain mine, and you keep a permanent right to use them inside your firm. `[LAWYER: assignment wording]`

**11. Your rights and my liability.** Nothing in these terms excludes, restricts or changes a right under the Australian Consumer Law that cannot be excluded. Where the law lets me limit my liability for breaking a consumer guarantee, it is limited to supplying the services again or paying the cost of having them supplied again. For any other claim, neither of us is liable to the other for more than the fee you paid. `[LAWYER: whether a $300 limit is fair for a breach of section 3, when I may have seen a client's records]`

**12. Independence.** [Your firm] is independent and is not affiliated with or endorsed by Anthropic.

**13. Law.** The law of [state or territory], Australia, applies to these terms.

---

## Notes for you (delete before sending)

- Replace `[Your full name]` and `[number]` with the name and number on your ABN, and `[email]` with the address firms can write to. A firm needs an address to claim the refund. Replace `[Your firm]` with your own name until you have a business name.
- Replace `[GST line]` with the sentence that fits, after you have asked your accountant. Not registered: "I am not registered for GST, so no GST is added." Registered: "Prices include GST." In that case the fee in section 7, the refund in section 8 and the credit in section 9 all become $330.
- Remove section 8 if you are not offering the refund, or section 9 if you stop offering the credit. Then renumber the sections after it, and remove every `[LAWYER]` note once the review is done.
- The website has its own copy of these terms at `website/session-terms/`, so that a firm can read them before it ticks the box. This file is the master copy. After every change, run `python3 tools/make_terms_page.py`, or ask Claude to: it writes the same words to the website. `python3 tools/check_website.py` tells you if you forgot.
