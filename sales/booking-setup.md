# Set up booking and payment

When this is done, a business can book a working session without writing to you. Someone there opens your booking page, picks a time, answers a few questions, agrees to the session terms and pays $300 by card. The session then appears in your calendar and in theirs, with a link to the video call.

Three tools do the work:

| Tool | What it does | What it costs |
|---|---|---|
| Cal.com, free plan | The booking page, the reminders and the video call | Nothing |
| Stripe | Takes the card payment and pays it into your bank account | 1.65% + 30c for an Australian card, so $5.25 on $300. 3.5% + 30c for an overseas card, so $10.80. Stripe keeps this fee when you refund. |
| Google Calendar | Shows Cal.com when you are busy, and receives each booking | Nothing more: it comes with your mailbox |

Facts about these tools were read on 28 December 2026. The sources are at the end. Menus change, so go by what you see on screen.

## Who does what

Set up your business email first, with [`email-setup.md`](email-setup.md). Stripe and Cal.com both need an address that already receives mail, and customers see it.

Steps 1, 2, 4 and 5 need your own sign-in, so only you can do them.

| Step | Who |
|---|---|
| 1. Open a Stripe account for this business | You |
| 2. Create your Cal.com account and connect it to Claude | You |
| 3. Create the two booking pages | Claude, after you say yes |
| 4. Connect your calendar | You |
| 5. Connect Stripe and set the price | You |
| 6. Test a booking, then hold a 90-minute test call | You, with someone to help |
| 7. Put the links on the website | Claude makes the new file, you upload it |

## 1. Open a Stripe account for this business

Stripe asks for a separate account for each business that runs independently of the others. You can keep the same login.

1. Sign in to Stripe. If you already have an account there, click its name in the upper left corner and choose **New account**. If not, sign up at stripe.com with your business email address. A new account under an old login keeps that login. Customers do not see it: they see the support email in point 4.
2. Have these ready: your ABN, your legal name as it appears on the ABN, your business email address, a bank account for the payouts, best one that you use for this business only, and the address of your website. Put the website online first, because it can go there before anyone can book ([`website/README.md`](../website/README.md)). If it is not online yet, try the full link to your LinkedIn profile, with a description of what you sell. Stripe looks there for your name, what you sell, how to reach you, and your refund and cancellation rules, and may hold the account back until it finds them.
3. Describe the business in plain words. For example: "Paid 90-minute video sessions and consulting projects that set up marketing and sales workflows with AI tools inside Australian businesses. Sessions are paid by card at booking. Cancellations up to 24 hours before the session are refunded in full."
4. Open **Settings**, **Business**, **Business details**, and choose **Edit** under **Public details**. Every receipt shows your legal name and three things you enter here:
   - **Support email:** your business email address.
   - **Support address:** a PO box. If you leave it empty, Stripe shows the address of your business account, which may be your home. A small box costs a business [about $192 a year](https://auspost.com.au/business/receiving/po-boxes-and-locked-bags), and more at some post offices. No page was found that says whether Stripe takes one here, so ask its support before you rent it.
   - **Privacy policy:** once your website is online, the link to your session terms page with `#your-details` at the end. Until then, leave it empty if Stripe lets you. Ask the lawyer whether that part of the page is enough.

   Leave out your personal phone number.
5. In **Settings**, **Business**, **Customer emails**, turn on **Successful payments** and **Refunds**. Stripe then emails a receipt for each payment. By law you must give a receipt for anything over $75. To put your colour on it, open **Business**, then **Branding**, and use the codes in [`content/brand-colour.md`](../content/brand-colour.md).

**GST.** You are not registered (30 December 2026), so the price in step 5 is $300 and no GST is added. One registration covers every business you run under the same ABN, and the $75,000 threshold counts the income of all of them together, including what you expect in the next 12 months. If you register, every $300 a business sees becomes $330, the refund and the credit included, and your other prices change to their totals with GST too. The steps are under ["If you register for GST"](../website/README.md#if-you-register-for-gst) in the website's README.

**Invoices.** Write "invoice", never "tax invoice", because you are not registered. An invoice has to show that GST was not included, so put this line on it: "I am not registered for GST, so no GST is added." If a business pays by bank transfer, its bank can show it the name on your account. So use an account in the name that stands on the invoice.

**Card fees.** Do not add a card fee to the price. Since 1 October 2026 businesses in Australia can no longer add a surcharge to card payments.

## 2. Create your Cal.com account and connect it to Claude

Connecting it lets Claude create the pages for you. If you would rather do it by hand, sign up at cal.com/signup, use the settings in step 3 and skip the connector.

1. In Claude, open claude.ai/customize/connectors, click **Add**, then **Add custom connector**.
2. Give it the name `Cal.com` and the address `https://mcp.cal.com/mcp`.
3. Click **Connect**. On the Cal.com screen choose **Create account** and sign up with your business email address, not with the Google button of your personal account. Confirm the address and approve the connection. If Cal.com asks how you plan to use it, choose **For personal use**: that is the free plan.
4. Choose your username with care. It becomes part of every link you share. Use your own name, for example `cal.com/firstname-lastname`. Leave out "Claude" and "Anthropic". Short or common names cost a monthly fee, so pick one that is free.
5. Go back to your chat with Claude and say "Cal.com is connected".

## 3. Create the two booking pages

Claude shows you both pages first and creates them after you agree. If you do it by hand, these are the settings.

**Your hours.** One schedule for both pages: [your hours], in [your time zone]. Use the hours you will really keep. Weekday times that end by 7 pm suit a business best: later, or on a Saturday, it may have to pay its staff a higher rate. The source is under "The business's own staff" in [`australian-facts.md`](../launch_kit/australian-facts.md). Each business sees the times in its own time zone.

| Setting | Working session | Scorecard review |
|---|---|---|
| Name | Working session: one workflow in 90 minutes | Scorecard review |
| Link ending | `working-session` | `scorecard-review` |
| Length | 90 minutes | 15 minutes |
| Price | $300, set by you in step 5 | Free |
| Place | Cal Video | Cal Video |
| Time kept free before and after | 30 minutes each side | 15 minutes after |
| Shortest notice | 4 days, so that there is time to prepare | 1 day |
| How far ahead | 42 days | 21 days |
| Most in one day | 1 | 2 |
| Hide your email address | No: it is your business address, and a reply to the booking email should reach you | No |

**Text for the working session page.** Put in the link to your session terms. Look for the Australian storage setting yourself first, and put in the day you looked. The links are in the notes of [`data-handling-statement.md`](../contracts/data-handling-statement.md).

> We take one piece of your recurring marketing or sales work, write down how your team does it, and build it into a Claude workflow that prepares the work for a person to approve. Good first choices are replies to new enquiries, follow-ups on open quotes, the newsletter and posts, or the Monday report. It is a 90-minute video call. The person who does the work, or will do it, operates Claude while I guide.
>
> **You keep** the workflow file and a one-page summary with a reviewer's checklist.
>
> **You approve.** Nothing I set up sends, posts, spends, changes a price or deletes without a person at your business approving.
>
> **Your business decides first.** Your customers' details go into an AI tool, or in front of me, only after your business has checked its privacy policy and decided in writing which details may go in. Until then we work on sample data, or on records that nobody could link to a person. Anthropic stores data from its Claude apps in the United States. It may process the data in other countries too. On [the date you checked] I found no setting that keeps it in Australia.
>
> **What I do not do.** I do not run your marketing or your sales for you. I set up the workflows, and your own people run them. I am not a lawyer. Your business decides who it may write to and what it may claim, and asks its own adviser when it is not sure. Health, schools and childcare, finance, gambling, alcohol, and political or charity fundraising have rules of their own that I have not checked, so write to me at [email] before you book.
>
> **Price.** $300 in Australian dollars, paid by card when you book. I am not registered for GST, so no GST is added. If you go on to the audit, the $300 comes off its price.
>
> **Refund.** If the workflow has not run on at least one example by the end of the session, tell me within seven days and I will refund the $300. This is in addition to your rights under the Australian Consumer Law.
>
> **Changes.** You can move or cancel the session up to 24 hours before it starts, and a cancellation in that time is refunded in full. If you cancel later or do not attend, I will move the session once to a new time at no charge. I do not refund a change of mind after that point, because I will have prepared for your session and held the time. If I have to cancel, you choose a new time or a full refund.
>
> **After you book** I send a short note on what to bring and a small starter file to load before we meet. Allow about 30 minutes to prepare, or longer if customers' details have to come out of your examples.
>
> **Session terms.** [Link to your session terms] You accept them by ticking the box when you book, or by replying "I agree" to the booking email.
>
> [Your firm] is independent and is not affiliated with or endorsed by Anthropic.

**Questions on the working session page.** The name and email questions are already there.

| Question | Type | Needed? |
|---|---|---|
| Business name | Short text | Yes |
| Which piece of work would you like to build? | One choice: Replies to new enquiries. Follow-ups on open quotes. The newsletter and posts. The Monday report. Something else, or not sure yet. | Yes |
| Who will operate Claude in the session? First name and role | Short text | Yes |
| Which Claude plan does your business have? | One choice: Team or Enterprise. A personal plan. None yet. | Yes |
| Would you like a recording? I record only if you ask for it and everyone on the call has said yes. | One choice: Yes. No. Decide on the day. | Yes |
| Anything I should know? Please leave out your customers' names and details. | Long text | No |
| I have read the session terms and agree to them for my business. | Tick box, with a link to the terms | Yes |

A tick box can hold a link. Type the words "session terms" as `[session terms](https://www.[your web address]/session-terms/)`. That page shows the terms once a lawyer has reviewed them, and nobody gets the link to book before that. No website? Attach the terms to your message and write "I have read the session terms you sent me and agree to them for my business."

**Text for the scorecard review page.**

> Fifteen minutes on a video call to go through your scorecard result and the one area to start with. It is free. Bring your score. Please do not send customer information.
>
> [Your firm] is independent and is not affiliated with or endorsed by Anthropic.

Ask for two things: the business's name (needed) and the score out of 36 (not needed).

## 4. Connect your calendar

In Cal.com open **Settings**, **My account**, **Calendars** and choose **Connect your first calendar**. Connect the calendar of your business account, then your personal one, so that Cal.com offers no time when you are busy in either. Turn both on under **Check for conflicts**. Under **Add events to**, choose the business calendar. Claude can also give you the link.

## 5. Connect Stripe and set the price

Claude cannot do this step. The Cal.com connection has no setting for a price.

1. Go to cal.com/apps, find **Stripe** and install it. **Check the account name before you agree.** It must be the account you made for this business in step 1, not another one you own.
2. In Cal.com, open **Links**, then **Working session**, then **Payments & Seats**.
3. Turn on **Paid booking** and choose **Stripe**. Do not choose Cal Pay.
4. Enter 300 and choose **AUD**. Choose **Collect payment on booking**.
5. Set the refund policy to **If cancelled**, **1**, **calendar days**. This matches "up to 24 hours before" in the session terms.
6. Click **Save**. The button on the form should now say "Pay to book".

## 6. Test it before anyone else uses it

- [ ] Turn **Paid booking** off. Then book a session from a private browser window, with a different email address.
- [ ] Check the two confirmation emails and the calendar entry. They show your business email address, and not your personal one, your phone number or your home address.
- [ ] Answer the booking email from the other address. The answer should arrive in your business mailbox, because a business may accept the terms that way.
- [ ] Move the booking to another time, then cancel it.
- [ ] Turn **Paid booking** on again. The page shows $300, and the button says "Pay to book".
- [ ] Hold one full 90-minute call on Cal Video with two other people or devices, and share a screen. Cal.com's pages do not say whether the free plan limits the length of a call or can record one, so find out before a client does.

If the call drops or the quality is poor, change the place to Google Meet, which comes with your mailbox. On Business Starter a call can last 24 hours, but Meet cannot save a recording. Then name Google as the video company on the session terms page and in the data-handling page.

**Do not test with your own card.** Stripe's agreement prohibits that, and its [page on testing](https://docs.stripe.com/testing) says: "Don't use real card details." So look closely at your first real payment: the receipt, Stripe's fee, and that moving the session does not charge the business again. The first time a business cancels in time, check that the refund goes out.

## 7. Put the links on the website

Give Claude the two links. They go into `website/site-settings.js` as `bookingUrl` and `reviewCallUrl`. The website shows them only once a lawyer has reviewed the session terms, so there is nothing to upload before that. The steps are under ["Once a lawyer has answered"](../website/README.md#once-a-lawyer-has-answered).

If the website went online after step 1, put its address and the privacy link into Stripe now.

Both links contain your name. While this repository is public, put them only in the copy of the website that you publish.

Once a lawyer has reviewed the session terms, you can also send the link in a message to a business that has said yes, with the terms attached.

## Before you share the paid link

- [ ] An Australian lawyer has reviewed the session terms, and the copy a business gets has no "Draft" line and no `[LAWYER]` note in it. Until then, keep the paid link to yourself.
- [ ] A business can read the terms before it pays: on your website, or attached to your message.
- [ ] You have a business email address, and it is the one Stripe and Cal.com show.
- [ ] The price and the GST line are right, and they match on the booking page, in the session terms and on the website.
- [ ] Every test above passed.

## After each booking

Cal.com sends the confirmation. On the free plan you cannot change its wording, so send your own email within 24 hours, at weekends too. Read the answers first:

- **"Something else, or not sure yet."** Agree the work before you send the email, using the list under "Workflows that fit in 90 minutes" in the [run-sheet](working-session-runsheet.md). If nothing fits, refund the full amount.
- **A personal plan.** Their person operates in their own account, and only on sample data or on records that nobody could link to a person. Ask them to switch off model training in settings first. If taking the details out is too much work, they need no examples.
- **No Claude plan yet.** They need no examples either. You share your own screen, so leave out "One file to load first".
- **A health service, a school or childcare centre, or a business in finance, gambling, alcohol, or political or charity fundraising.** They have rules of their own that nobody here has checked. Offer the session on sample data only, or refund the full amount.

The email:

> **Subject:** Your working session on [day and date]: what to bring
>
> Hi [Name],
>
> Thank you for booking. We meet on [day, date and time] by video call. The link is in your calendar invitation.
>
> **What to bring.** The attached note says who should attend and how to prepare three examples. It takes about 30 minutes, or longer if customers' details have to come out first. Your customers' details go into an AI tool, or in front of me, only after your business has checked its privacy policy and decided in writing which details may go in. Until then we work on sample data, or on records that nobody could link to a person. If your business has already decided, please send me a copy of that decision by [the day before].
>
> **One file to load first.** I've attached a small starter file, a sample and one sentence to try. Please have [the person who will operate Claude] upload it in Claude ([the menu steps you checked today]), switch it on, attach the sample to a new chat and run the sentence once by [the day before]. If it doesn't work, tell me and we'll fix it before the session.
>
> **Terms.** A copy of the session terms you agreed to is attached.
>
> [Your name]

Attach the Word copies of [`working-session-what-to-bring.md`](working-session-what-to-bring.md) and the session terms, and the starter file for the workflow they chose. Fill in the brackets first. The terms must have no "Draft" line and no `[LAWYER]` note left. The table in [`practice_lab/README.md`](../practice_lab/README.md) says which file, sample and sentence go together. For a business on a Team plan, add the settings list from the [run-sheet](working-session-runsheet.md).

## When plans change

| What happens | What you do |
|---|---|
| They cancel more than 24 hours before | Nothing. Check in Stripe that the refund has gone. |
| They cancel later, or do not attend | Move the session once to a new time at no charge. A change of mind is not refunded after this point. If the problem was on your side, refund it. |
| You have to cancel | They choose a new time or a full refund. Refund it in Stripe: open the payment and choose **Refund**. Do not rely on Cal.com to do it. |
| The workflow did not run by the end | If they tell you within seven days, refund the full amount in Stripe. If they tell you later, do not refuse because of the date. Their rights under the Australian Consumer Law still apply. |
| None of your times suit them | Agree a time by email and put it in your calendar yourself. Send the fallback email in the [run-sheet](working-session-runsheet.md), with the terms and an invoice. |
| They want to pay by bank transfer | The same. Hold the time once the payment has arrived, and send a receipt yourself. |

## Sources

Read on 28 December 2026, and those marked * again on 30 December 2026.

- Cal.com: [calendars](https://cal.com/help/my-account/calendars-and-conferencing)*, [the first screens](https://cal.com/help/quick-start/complete-onboarding)*, [hiding your email address](https://cal.com/help/event-types/hideorganizersemail)*, [paid bookings](https://cal.com/help/bookings/paid-bookings), [plans](https://cal.com/pricing), [connecting an AI assistant](https://cal.com/docs/mcp-server), [usernames](https://cal.com/help/quick-start/create-account), [links in a tick box](https://cal.com/blog/v-3-2)
- Stripe: [prices in Australia](https://stripe.com/au/pricing), [more than one account](https://docs.stripe.com/get-started/account/multiple-accounts), [receipts](https://docs.stripe.com/receipts)*, [testing](https://docs.stripe.com/testing)*, [the support address](https://docs.stripe.com/invoicing/customize)*, [when a website is needed](https://support.stripe.com/questions/business-website-for-account-activation-faq)* (read as a search excerpt)
- Google and Australia Post: [what each plan's video calls allow](https://workspace.google.com/pricing.html)*, [the price of a PO box](https://auspost.com.au/business/receiving/po-boxes-and-locked-bags)* (read as a search excerpt)
- Australian rules: [receipts and your customers' rights](https://business.gov.au/legal/fair-trading/australian-consumer-law-and-your-business), [invoices](https://business.gov.au/finance/payments-and-invoicing/how-to-invoice), [card surcharges](https://business.gov.au/news/card-payment-surcharge-changes), [registering for GST](https://www.ato.gov.au/businesses-and-organisations/gst-excise-and-indirect-taxes/gst/registering-for-gst) (read as a search excerpt)
