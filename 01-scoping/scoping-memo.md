# SOC 2 Scoping Memo: Quillstead, Inc.

| | |
|---|---|
| **To** | Dana Whitfield (CEO), Marcus Ojo (CTO) |
| **From** | Jessica Barnwell, GRC Analyst |
| **Date** | Day 3 of engagement |
| **Status** | Draft for client sign-off on Day 5 |

> Fictional client. Prepared as a portfolio exercise.

## 1. Recommendation in one paragraph

Scope the first SOC 2 report to **Quillstead People Cloud** and the systems that run it, covering the **Security, Availability, and Confidentiality** Trust Services Criteria. Pursue a **Type 1 report first**, targeted roughly 75 days after kickoff, and start a **6-month Type 2 observation window** right after the Type 1 point-in-time date. Defer Processing Integrity and Privacy to the year-two report. This gets sales a report they can hand to prospects this quarter while building the evidence trail a Type 2 needs.

## 2. Why Quillstead needs SOC 2

Three mid-market deals worth about $410K in combined ARR are stalled at security review, and one deal was lost last quarter for the same reason. Each prospect asked for a SOC 2 report by name. Quillstead holds Social Security numbers, bank account numbers, and salaries for about 22,000 people, so prospects are right to ask.

## 3. System in scope

**The system:** Quillstead People Cloud, the production payroll and HR platform, plus the people, processes, and tools that build, run, and support it.

| Component | In scope | Notes |
|---|---|---|
| AWS production account (us-east-1) | Yes | EKS, RDS PostgreSQL, S3, KMS, CloudTrail, GuardDuty |
| AWS backup region (us-west-2) | Yes | Backup copies and disaster recovery |
| AWS staging account | Partial | In scope only for change management (code passes through it). Must hold no production data. |
| GitHub organization | Yes | Source code, pull request reviews, GitHub Actions deploy pipeline |
| Google Workspace | Yes | Identity provider; joiner, mover, and leaver process runs here |
| Company MacBooks (MDM) | Yes | Endpoints that can reach production and customer data |
| Datadog, PagerDuty | Yes | Monitoring, alerting, incident response |
| Zendesk | Yes | Customers send employee data in support tickets |
| Slack, Jira | Yes, as supporting tools | Change tickets and incident records live here |
| Marketing website, CRM | No | No customer employee data |
| ACH bank partner | Carved out | Subservice organization. Quillstead relies on the partner's own SOC report and lists complementary subservice organization controls (CSOCs) in the system description. |
| AWS | Carved out | Subservice organization. Rely on AWS's SOC 2 report for physical and infrastructure controls. |

**People in scope:** all 40 employees and any contractors with access to in-scope systems.

## 4. Trust Services Criteria

| Category | Decision | Reasoning |
|---|---|---|
| **Security** (Common Criteria CC1 to CC9) | **In scope** | Required for every SOC 2 report. |
| **Availability** (A1.1 to A1.3) | **In scope** | Payroll has a hard deadline. If the platform is down on a pay date, 22,000 people don't get paid on time. Customer contracts already promise 99.9% uptime, so prospects expect evidence. Backups exist but have never been restored as a test, so this category also forces a real gap to close. |
| **Confidentiality** (C1.1 to C1.2) | **In scope** | Salary data, tax forms, and customer contracts are confidential information with clear retention and disposal duties. The controls overlap heavily with work we are doing anyway (data classification, encryption, disposal). |
| **Processing Integrity** (PI1.1 to PI1.5) | **Deferred to year two** | It fits payroll well (are the calculations right?), but the controls need a mature QA and reconciliation process with documented evidence. Quillstead's release testing is not there yet. Adding it now would put the Type 1 date at risk. Revisit after the first Type 2. |
| **Privacy** (P1 to P8) | **Deferred, possibly indefinitely** | Quillstead is a processor; the employer customer controls notice and consent. Privacy criteria are written mostly for data controllers. Confidentiality plus a clear data processing agreement covers what prospects are actually asking. Revisit if a prospect asks for it explicitly. |

## 5. Type 1 or Type 2

| Option | Pros | Cons |
|---|---|---|
| **Type 1 first, then Type 2** (recommended) | A report sales can share in about 75 days; a smaller first audit makes the team practice before the harder one | Two audits in year one cost more; some sophisticated buyers will see a Type 1 as a stepping stone |
| **Straight to Type 2** with a 3-month window | One audit, and the report more buyers want | The earliest report lands around day 150 or later, since the window can't start until controls are running. That likely loses at least one of the three stalled deals. |

**Call:** Type 1 first. The business problem is deals stuck today. A Type 1 plus a letter describing the Type 2 timeline is enough for most mid-market security reviews. Dana should confirm with the three prospects that a Type 1 will unblock their review before we commit, which takes one email each.

## 6. Timeline

| Milestone | Target |
|---|---|
| Kickoff | Day 1 |
| Scope signed off (this memo) | Day 5 |
| Risk assessment complete | Day 10 |
| Milestone review 1: policies drafted, gaps ranked | Day 15 |
| Policies approved and published, training launched | Day 20 |
| Critical gaps closed (access reviews, offboarding, backup restore test) | Day 25 |
| Milestone review 2: readiness check, auditor shortlist | Day 30 |
| Auditor engaged | Day 30 to 40 |
| Type 1 point-in-time date | About Day 75 |
| Type 2 observation window | 6 months starting after the Type 1 date |

## 7. Assumptions and risks

1. **Marcus is the interim security lead.** He is also CTO. If he can't give the project about 4 hours a week, the Day 30 date slips. Recommend naming a security owner on the platform team within 90 days.
2. **Staging holds no production data.** Not yet confirmed. If it does, staging comes fully into scope.
3. **Bank partner has a current SOC 1 or SOC 2 report** Quillstead can obtain. If not, the carve-out needs more compensating monitoring.
4. **Former contractor access.** Two former contractors still had GitHub access at discovery. Remove it this week; it is the first finding an auditor would raise.
5. **No GRC platform yet.** This kit works in Google Drive. If Quillstead buys a compliance automation platform, the control matrix is built to load into it (see `07-grc-platform/`).

## 8. Decisions needed by Day 5

- [ ] Approve the system boundary in section 3
- [ ] Approve Security, Availability, and Confidentiality as the criteria in scope
- [ ] Approve Type 1 first, Type 2 to follow
- [ ] Dana confirms with the three prospects that a Type 1 report unblocks their review
- [ ] Confirm staging holds no production data
