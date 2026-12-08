# Change Management Policy

| | |
|---|---|
| **Policy owner** | Marcus Ojo, CTO |
| **Approved by** | Dana Whitfield, CEO |
| **Version** | 1.0 (draft) |
| **Review cycle** | Annually |
| **SOC 2 criteria** | CC8.1, CC7.1, CC5.2 |

> Fictional company. Portfolio exercise.

## 1. Purpose

Make sure changes to Quillstead People Cloud and its infrastructure are planned, reviewed, tested, and approved before they reach production, so a change doesn't break payroll or open a security hole.

## 2. Scope

All changes to production code, infrastructure (including infrastructure-as-code), database schemas, and production configuration.

## 3. Policy statements

### 3.1 Standard changes
1. Every change starts as a Jira ticket or a GitHub issue that says what is changing and why.
2. Work happens on a branch. The `main` branch is protected: no direct pushes, no force pushes, and branch protection cannot be bypassed by administrators.
3. Every pull request needs **at least one approval from someone other than the author** before it can merge. (CC8.1)
4. Automated tests and security checks (dependency scanning and static analysis) must pass before merge.
5. Merged code deploys to staging, then to production through the GitHub Actions pipeline. Only the pipeline can deploy to production; people do not deploy by hand.
6. The pull request, its approvals, and the deploy log are the evidence of the change.

### 3.2 Changes that need more review
These need approval from the CTO or platform lead in addition to the normal review:
- Changes to authentication, authorization, or encryption
- Changes to payroll calculation or money-movement logic
- Database migrations that change or delete data
- Changes to network rules, IAM policies, or logging

### 3.3 Emergency changes
- If a production issue is hurting customers and a fix can't wait for normal review, an engineer may merge with approval from the on-call lead given in Slack or PagerDuty.
- A full pull request review must happen within 2 business days after the change. The emergency change is logged and reviewed at the next quarterly leadership review.

### 3.4 Separation of environments
- Development, staging, and production run in separate AWS accounts.
- Production customer data must not be copied to development or staging. Test data is synthetic or masked.

### 3.5 Infrastructure changes
- AWS infrastructure is managed in code and goes through the same pull request process.
- Manual console changes in production are allowed only in emergencies and are recorded in the incident ticket.

### 3.6 Monitoring for unauthorized changes
- AWS CloudTrail and configuration monitoring alert the platform team to production changes made outside the pipeline. (CC7.1)

## 4. Exceptions and enforcement

See the Information Security Policy.

## 5. Revision history

| Version | Date | Author | Change |
|---|---|---|---|
| 1.0 | Day 15 | J. Barnwell | First draft |
