# SOC 2 Starter Kit: A 30-Day Compliance Foundation for a 40-Person SaaS Company

A complete SOC 2 readiness kit for a fictional payroll and HR SaaS company, built the way a GRC consultant would deliver it to a new client in the first 30 days: scope, policies, controls, kickoff, and a milestone plan.

> **All data is fictional.** Quillstead, Inc., its people, customers, and numbers are invented. No real company data was used.

## The job

**Workstreet: GRC Analyst I (Special Programs)**
[Job posting](https://ats.rippling.com/workstreet/jobs/1f891da8-04c0-44a5-bbe2-959290a4cfec)

## The requirement it proves

The role asks for someone who can:

- **Stand up a compliance foundation for new clients fast.** The Special Programs team describes establishing a compliance foundation in 30 days.
- **Lead client kickoff and milestone review meetings.**
- **Author security policies** a client needs for certification readiness.
- **Implement controls** aligned with SOC 2 and similar frameworks, and work with GRC platforms like Vanta or Drata.

This repo is that first 30 days, done end to end for one client.

## What I built

| # | Deliverable | File | What it shows |
|---|---|---|---|
| 0 | Client profile | [`00-company-profile.md`](00-company-profile.md) | The fictional client: team, data, stack, and current gaps |
| 1 | Scoping memo | [`01-scoping/scoping-memo.md`](01-scoping/scoping-memo.md) | System boundary, carve-outs, Trust Services Criteria in scope, and the Type 1 vs Type 2 call with reasoning |
| 2 | 10 core policies | [`02-policies/`](02-policies/) | Information Security, Access Control, Acceptable Use, Change Management, Incident Response, Risk Management, Vendor Management, BC/DR, Data Classification and Retention, Operations Security. Each is mapped to the SOC 2 criteria it supports. |
| 3 | Control matrix | [`03-controls/control-matrix.xlsx`](03-controls/control-matrix.xlsx) ([CSV](03-controls/controls.csv)) | 63 controls with owners, frequency, evidence required, evidence received through the IRL, policy and TSC mapping, and a live coverage check showing all 38 in-scope criteria are covered |
| 4 | Kickoff deck and script | [`04-kickoff/`](04-kickoff/) | 9-slide client kickoff with speaker notes, plus a timed 5-minute script |
| 5 | 30-day tracker | [`05-tracker/30-day-tracker.xlsx`](05-tracker/30-day-tracker.xlsx) ([CSV](05-tracker/30-day-tracker.csv)) | 30 tasks with owners, dependencies, and a day-by-day grid; six milestones |
| 6 | Milestone review template | [`06-milestones/milestone-review-template.md`](06-milestones/milestone-review-template.md) | Pre-read and agenda for the Day 15 and Day 30 reviews, with example entries |
| 7 | GRC platform mapping | [`07-grc-platform/grc-platform-mapping.md`](07-grc-platform/grc-platform-mapping.md) | Which controls a Vanta- or Drata-style platform could monitor automatically, and how to migrate |
| 8 | Coverage check script | [`scripts/coverage_check.py`](scripts/coverage_check.py) | Fails if any in-scope criterion has no control, or any control lacks an owner or policy |
| 9 | Information request list (IRL) | [`08-IRL/Quillstead_SOC2_IRL.xlsx`](08-IRL/Quillstead_SOC2_IRL.xlsx) | 80 document and evidence requests I created from the control matrix, each tied to SOC 2 criteria and control IDs, with an owner and due day. Sent before kickoff to start the gap analysis early |

### Kickoff walkthrough (recording)

▶️ **[5-minute recorded kickoff](https://www.loom.com/share/e4aaa2c4a5be4499a736668745dcb70a?t=302)**: the kickoff deck presented as if the client's CEO and CTO were on the call.

## Key decisions

These are the judgment calls a hiring manager should look at first:

1. **Security + Availability + Confidentiality.** Availability is in because payroll has a hard deadline and contracts already promise 99.9% uptime. Confidentiality is in because salaries and tax forms are the core data.
2. **Processing Integrity deferred**, even though it fits payroll. The controls need a mature QA and reconciliation process the client doesn't have; adding it would put the first report date at risk.
3. **Privacy deferred.** The client is a processor; its customers own the employee relationship.
4. **Type 1 first, then Type 2.** The business problem is deals stalled today. The plan names the assumption it rests on (prospects will accept a Type 1) and makes confirming it a Day 5 action.
5. **AWS and the bank partner carved out** as subservice organizations, with annual review of their SOC reports built into the vendor controls.
6. **Payroll fraud treated as a first-class risk**: bank-detail change alerts and verification steps appear in the risk policy, the AUP, and a detective control.
7. **Information request list sent before kickoff.** I built the IRL from the control matrix and sent it ahead of Day 1, so document collection started early and the kickoff could present real initial findings. The gap analysis is then validated and ranked by risk by Day 14.

## How to run it

**Read it:** start with the scoping memo, then the kickoff deck. Everything else supports those two.

**Use it as a template:**
1. Upload the `.xlsx` and `.pptx` files to Google Drive and open them with Google Sheets and Slides. Paste the Markdown policies into Google Docs.
2. Replace Quillstead details with your client's.
3. Update the yellow cells (Owner, Status, Target day) in the control matrix; the Summary and TSC Coverage tabs update themselves.

**Check coverage** (Python 3, standard library only):

```bash
python3 scripts/coverage_check.py
```

Expected output: 63 controls, 38 of 38 criteria covered, and a short list of criteria covered by only one control. The script exits with code 1 if it finds a gap, so it can run in CI on every pull request that changes `controls.csv`.

## What I would do differently in production

- **Interview before writing.** Here I invented the client's current state. In a real engagement, the gap list and control statuses come from discovery calls, screenshots, and system exports, and the policies would be adjusted to match how the team actually works rather than the other way around.
- **Start in the client's GRC platform if they have one.** Writing policies and controls in Drive works, but a platform with integrations would collect much of the evidence automatically from day one.
- **Have legal review retention and notification.** The retention periods and breach-notification timelines are reasonable defaults, not legal advice. A real client's counsel needs to confirm them against state laws and customer contracts.
- **Right-size the policies with the client.** Ten policies is the brief. Some clients would rather have fewer, shorter documents; auditors care that policies are followed, not that they are long.
- **Confirm with an auditor early.** Before locking scope, I'd check the carve-out approach and the Type 1 timeline with the audit firm the client is likely to pick.
- **Treat the control matrix as code.** Keep `controls.csv` as the source of truth, review changes through pull requests, and run the coverage check in CI.

## What I learned

- I learned that a SOC 2 kickoff only works when every piece tells the same story: the deck, the script, the tracker, and the IRL all need the same dates, owners, and scope, or the client loses trust in the plan. 
- I learned that a scoping decision is not easy: choosing what's in, what's carved out, and which criteria to include takes real tradeoffs, and one open question, like whether staging holds production data, can change the whole boundary.

<!-- Write this section yourself. It's the part that shows judgment. Some prompts: -->
<!-- - Which scoping decision was hardest, and what would have changed your mind? -->
<!-- - What surprised you about mapping controls to the Trust Services Criteria? (e.g., which criteria were easy to over-cover, which were thin) -->
<!-- - What did you edit most in the AI first drafts, and why? -->
<!-- - What would you ask a real founder on the kickoff call that you couldn't ask a fictional one? -->

## Repo structure

```
.
├── README.md
├── 00-company-profile.md
├── 01-scoping/scoping-memo.md
├── 02-policies/                 10 policies, Markdown
├── 03-controls/                 control-matrix.xlsx, controls.csv
├── 04-kickoff/                  kickoff-deck.pptx, kickoff-script.md
├── 05-tracker/                  30-day-tracker.xlsx, 30-day-tracker.csv
├── 06-milestones/               milestone-review-template.md
├── 07-grc-platform/             grc-platform-mapping.md
├── 08-IRL/                      Quillstead_SOC2_IRL.xlsx
└── scripts/coverage_check.py
```

## Tools

Google Docs, Sheets, and Slides for editing; Claude for first drafts; human review and editing for every document. Built as Project 2 of 30 for the GRC Engineering club's Get Hired Month.
