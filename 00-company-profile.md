# Client Profile: Quillstead, Inc.

> **Fictional company.** Quillstead, its people, customers, and numbers are invented for this portfolio project. Any resemblance to a real company is coincidental.

## At a glance

| | |
|---|---|
| **What they sell** | Quillstead People Cloud: payroll, benefits enrollment, and HR records for US companies with 20 to 200 employees |
| **Founded** | 2021, remote-first, incorporated in Delaware, leadership based in Raleigh, NC |
| **Headcount** | 40 |
| **Customers** | ~310 employer customers covering ~22,000 of their employees |
| **ARR** | ~$6.8M |
| **Why SOC 2, why now** | Three mid-market deals (~$410K combined ARR) are stalled at security review. Each prospect asked for a SOC 2 report. One deal was lost last quarter for the same reason. |

## People (client-side contacts)

| Name | Role | Kit role |
|---|---|---|
| Dana Whitfield | CEO and co-founder | Executive sponsor, policy approver |
| Marcus Ojo | CTO and co-founder | Technical owner, security lead (interim) |
| Leo Castellanos | Platform Engineering Lead | Control owner: AWS, CI/CD, logging, backups |
| Priya Raman | Head of People Operations | Control owner: onboarding, offboarding, training, background checks |
| Tasha Greene | Head of Customer Success | Control owner: customer communications, support tooling |
| Owen Pratt | Finance and Operations Manager | Control owner: vendor contracts, insurance |

**Consultant:** Jessica Barnwell, GRC Analyst (engagement lead)

## Headcount by team

| Team | People |
|---|---|
| Engineering (product) | 14 |
| Platform / DevOps | 3 |
| Product and design | 3 |
| Payroll operations and support | 6 |
| Sales and customer success | 9 |
| G&A (finance, people ops, legal ops) | 3 |
| Executives | 2 |
| **Total** | **40** |

## Data they hold

Quillstead processes data on behalf of employer customers. Per employee record, that includes:

- Full name, home address, date of birth
- Social Security number
- Bank account and routing numbers for direct deposit
- Salary, bonus, deductions, and tax withholding (W-4) elections
- Benefits elections, which may reveal dependents and family status

This is the data that makes prospects ask for SOC 2. A breach here is identity theft at scale, not just an embarrassing email.

## Technology stack

| Layer | System |
|---|---|
| Cloud | AWS: production in us-east-1, backups replicated to us-west-2 |
| Compute | Containerized services on Amazon EKS |
| Data | Amazon RDS for PostgreSQL (encrypted with AWS KMS), Amazon S3 for pay stubs and tax documents |
| Code and CI/CD | GitHub (organization with SSO), GitHub Actions deploying to EKS |
| Identity | Google Workspace as identity provider, SSO to AWS, GitHub, and SaaS tools |
| Endpoints | Company-issued MacBooks, managed with an MDM |
| Monitoring | Datadog (metrics, logs, uptime), PagerDuty (on-call), AWS CloudTrail and GuardDuty |
| Collaboration | Slack, Jira, Google Drive |
| Support | Zendesk |
| Money movement | ACH origination through a bank partner and its processing API (subservice organization) |

## Current security posture (from discovery call)

**Already in place, but not documented:**
- SSO through Google Workspace for most tools; MFA enforced in Google Workspace
- Pull requests need one approval before merging to `main` in the core repos
- RDS and S3 encryption at rest are turned on
- Nightly RDS snapshots
- Datadog alerting with a PagerDuty rotation

**Gaps:**
- No written security policies of any kind
- No formal risk assessment ever performed
- No access reviews; two former contractors still had GitHub access as of discovery
- No security awareness training program
- No vendor inventory or vendor risk reviews
- Backups have never been restored as a test
- No incident response plan; the last incident (a mis-sent pay stub email in 2025) was handled in Slack with no record
- Background checks done for some hires but not all
