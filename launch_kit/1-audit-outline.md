# Audit plus first workflow: delivery outline

The audit is the offer that separates you from Anthropic's free onboarding. In three weeks a firm gets its recurring work reviewed and measured, one workflow built around its own procedure and run by its team on live work, a one-page AI policy and a written roadmap. A follow-up measurement comes about 30 days later. The launch price is $2,500, rising to $3,500 after five deliveries.

Budget 20 to 25 hours of your own time per audit. At $2,500 that works out to $100 to $125 an hour. This is a planning figure, not a benchmark, so track your real hours on the first three audits.

## Who it is for

Sell it to a firm that meets all of these:

- Owner-led bookkeeping, accounting or outsourced back-office firm of roughly 10 to 50 people
- Client books in QuickBooks Online or Xero, with email and files in Google Workspace or Microsoft 365
- An owner or operations lead who will give about five hours over three weeks, and two or three staff who will each give an hour or two
- Willing to buy its own Claude Team seats

Narrow the scope first, or do not sell it, when:

- The work depends on protected health information. Team plans cannot be made HIPAA-ready; that takes Enterprise, which has a 20-seat minimum (see `product-facts.md`).
- The firm wants tax-return information in scope before its written information security plan covers AI tools.
- The firm wants an agent to send payments or client emails without a person approving each one.
- Nobody with authority will attend the kickoff and the readout.

## Before kickoff

- [ ] Services agreement and statement of work signed; first payment received, less the $200 if the firm paid for a working session
- [ ] Claude Team workspace bought by the firm in its own name. The minimum is two seats, at a list price of $20 per standard seat a month billed annually or $25 billed monthly (read on December 27, 2026; see `product-facts.md`).
- [ ] Agreement on how you will work in the firm's workspace (see "Working in the firm's workspace" below). Never run client work through your own subscription, and never share a login.
- [ ] One person named as the firm's AI lead
- [ ] List of systems in use: ledger, payroll, practice management, document storage, email
- [ ] If the firm prepares tax returns, whether its written information security plan covers AI tools. Ask to see the relevant section if they are willing to share it.
- [ ] Agreement on which client files may be used for testing: redacted records, or one client who has consented

## Working in the firm's workspace

Anthropic's help pages, read on December 27, 2026, set two rules that shape how you work. Each Team seat belongs to one named individual, and nobody else may use it. An invitation must go to an address on one of the organization's allowed email domains. An Owner can add domains to that list. Neither the help pages nor the Commercial Terms mention outside consultants, so ask Anthropic (see `sales/three-inquiries.md`).

There are two ways to work, and the first needs no answer from Anthropic:

1. **The firm's AI lead operates, and you guide.** You write and test the skill on sample or de-identified records outside the firm's workspace. The firm approves that use in the statement of work. The AI lead then loads it and runs it on real records while sharing their screen. This is slower, and it leaves the AI lead able to run everything without you.
2. **You hold your own seat in the firm's workspace.** The Owner invites you as a named individual, either at an address on the firm's domain or after adding your business email domain to the allowed list. The firm pays for the seat and removes it at handover.

Start with the first. Move to the second only if the firm prefers it and Anthropic has confirmed it is permitted.

## Week 1: discover and measure

**Kickoff (60 minutes, owner and AI lead).** Agree the goal in one sentence, the data rules, who you will interview and the date of the readout.

**Interviews (30 to 45 minutes each).** Talk to the owner, the operations lead and two or three people who do the recurring work. Ask:

1. Walk me through the last month-end close for one client. What happened first, and what happened last?
2. Which step do you dread? Which one gets redone most often?
3. What do you chase clients for, and how many times before you get it?
4. What do you copy from one system into another?
5. Which report or email do you write again every month with small changes?
6. When did a mistake last reach a client, and how was it caught?
7. Which AI tools do you use now, on which account, and for what?
8. Which recurring task would you most like off your plate, and why?

**Process inventory.** Fill in one row for each recurring process.

| Process | Who does it | How often | Volume a month | Minutes each | Systems touched | Data sensitivity | Rework or errors | Pain (1–5) |
|---|---|---|---|---|---|---|---|---|
| [Bank reconciliation] | | | | | | | | |
| [Client document requests] | | | | | | | | |

**Baseline.** For the top three to five candidates, measure before you change anything:

- Hours per cycle, timed on three to five real instances
- Elapsed days from start to finish
- Rework or error rate
- Monthly volume

A job with no baseline produces no case study. Do not skip this step, even when the client is impatient to see something built.

**AI-use snapshot.** Record who uses which AI tools on which accounts today, whether any policy exists, and whether the security plan mentions AI.

## Week 2: choose and build

**Score the candidates.** Give each one 1 to 5 on every criterion and add the scores.

| Criterion | What a 5 looks like |
|---|---|
| Impact | Takes many hours a month today, or holds up a deadline |
| Feasibility | Data reachable through an available connector; steps already written down |
| Low risk | Read-only, low-sensitivity data, with errors caught in review |
| Time to value | Can be live within a week |

**Pick the first workflow by these rules.** If the top scorer breaks one, take the next.

- It reads data and prepares work. A person approves anything that changes the books or leaves the firm.
- It uses no tax-return information.
- One team runs it at least weekly, so results show within the three weeks.

**Candidate workflows for bookkeeping and accounting firms.** The last column names skills in Anthropic's Small Business plugin to start from, using the names installed on December 26, 2026. Those skills are written for a business doing its own books, so expect to adapt them for a firm serving many clients. Also check whether Intuit's Accountant Suite plugin, released in December 2026, already covers the job.

| Workflow | What Claude prepares | What a person approves | Start from |
|---|---|---|---|
| Month-end close exceptions | Reconciliation exceptions and a close-status summary for each client | Every adjustment | `month-end-prep`, `close-month` |
| Client document chasing | Reminder emails for missing statements and receipts | Each send | Custom skill |
| Monthly report commentary | Draft variance commentary from the P&L and balance sheet | The final text | `report-builder` |
| Weekly firm report | One pack across ledger, payroll and practice-management data | Nothing is sent; read-only | `report-builder`, `report-pack` |
| Bill coding | Proposed coding for each bill, staged for review | Coding and payment | `ap-processor`, `pay-the-bills` |
| Overdue invoice reminders | Draft reminders ranked by age and amount | Each send | `invoice-chase` |
| Payroll prep checks | Timesheet totals and anomalies before the run | The payroll run | `payroll-prep` |
| Shared inbox triage | Mail sorted into needs-reply, drafted and for-information | Each reply | `inbox-manager` |
| Engagement letters and proposals | Drafts from the firm's own templates | The final document | `proposal-builder` |

The first four are the safest starting points. Outside marketing, reporting was the most common use case at Anthropic's small-business workshops. The best-documented result in this industry, by Anthropic's own account, is a 20-person bookkeeping firm that cut a two-hour monthly report to about ten seconds. The same firm built redaction of personal data and a register of its workflows before rolling out to staff. Leave payroll for later, because it carries the most personal data.

**Build.** Write the firm's own procedure into a custom skill. Test it on three to five past instances where the correct result is known, and write down each way it failed. Then draft the reviewer's checklist: what the person approving must look at every time.

**Draft the policy.** Fill in [`3-ai-acceptable-use-policy-template.md`](3-ai-acceptable-use-policy-template.md) with the owner.

## Week 3: put it to work and hand over

- **Train (60 to 90 minutes).** Run the workflow with the team on live work. Walk through the reviewer's checklist and the policy.
- **Supervise the first live cycle** and measure the same four numbers again. One cycle is not a trend, so say that and book a second measurement at 30 days.
- **Write the roadmap:** the next three to five workflows in ranked order, the seat plan, the decisions the firm must make about data, and a fixed-price proposal for the rollout and the care plan.
- **Readout (60 minutes, owner and AI lead).** Present the baseline, the first result, the policy and the roadmap.
- **Handover file:** what was built and where it lives, which accounts and connectors were set up, who has access, how to turn each piece off, and who owns it now.

## What the firm receives

- [ ] Process inventory with baseline measurements
- [ ] One workflow built around the firm's procedure, tested on past work and run by the team on live work, with its skill files and reviewer's checklist
- [ ] One-page AI acceptable-use policy, ready for the firm's adviser to review and the team to sign
- [ ] Training session, and its recording if the firm wants one
- [ ] Before-and-after measurements for the first workflow
- [ ] Roadmap with a fixed-price rollout proposal
- [ ] Handover file

## What the audit does not include

- More than one workflow, or more than one team. That is the rollout.
- Tax-return information or protected health information
- Anything that pays, sends, files or deletes without a person approving
- Custom integrations beyond the available connectors
- A promise of hours or money saved. You report what was measured.

## Rules to hold yourself to

- **Measure first.** Nate Herk's advice for audits, as quoted in the research notes, applies: "Do not take the order and immediately start building."
- **The client owns everything.** The workspace, any API keys and everything built belong to the firm.
- **No unapproved write access.** No agent gets write access to money, client communications or client records without a human approval step and a tested way to restore.
- **Schedule only reports.** Anthropic advises against scheduled tasks that touch sensitive files, send messages, make purchases or take actions that are hard to undo (see `product-facts.md`).
- **Use what the plan measures.** Where the firm's plan includes usage analytics, report weekly active users and skill use from there. Otherwise keep a simple weekly tally with the AI lead.
- **Ask for the case study in writing** at the readout, and publish numbers only with the firm's approval.
