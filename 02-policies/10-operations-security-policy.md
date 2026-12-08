# Operations Security Policy

| | |
|---|---|
| **Policy owner** | Leo Castellanos, Platform Engineering Lead |
| **Approved by** | Dana Whitfield, CEO |
| **Version** | 1.0 (draft) |
| **Review cycle** | Annually |
| **SOC 2 criteria** | CC6.1, CC6.6, CC6.7, CC6.8, CC7.1, CC7.2 |

> Fictional company. Portfolio exercise.

## 1. Purpose

Set the day-to-day technical rules that keep Quillstead's systems secure: logging, monitoring, vulnerability management, encryption, and endpoint protection.

## 2. Scope

All production systems, the CI/CD pipeline, and company laptops.

## 3. Policy statements

### 3.1 Logging
- AWS CloudTrail is on in all accounts and sends logs to a separate, locked-down logging account. (CC7.2)
- People Cloud writes audit logs for logins, admin actions, support access to customer accounts, and changes to bank details.
- Google Workspace (including SSO sign-in events) and GitHub audit logs are kept.
- Logs are kept for at least 1 year and protected from changes or deletion by the people whose actions they record.

### 3.2 Monitoring and alerting
- AWS GuardDuty is on in all accounts. Findings rated high or above page the on-call engineer. (CC7.2)
- Datadog alerts on unusual events, including: many failed logins, admin role changes, IAM changes outside the pipeline, and bulk export of customer data.
- **Fraud signal:** changes to an employee's direct-deposit bank account trigger an email to the employee and are logged, because payroll diversion is a known fraud pattern. (CC7.2, CC3.3)
- The on-call engineer reviews and closes or escalates every high alert, and records the outcome.

### 3.3 Vulnerability management
- Production container images and dependencies are scanned on every build and at least weekly. (CC7.1)
- An external penetration test of People Cloud is done at least once a year by a qualified third party. Findings are tracked in Jira.
- Fix timelines from the time a vulnerability is found:

| Severity | Fix within |
|---|---|
| Critical | 7 days |
| High | 30 days |
| Medium | 90 days |
| Low | Best effort |

- Anything that can't be fixed in time needs a documented exception under the Information Security Policy.

### 3.4 Configuration baselines
- AWS accounts follow a security baseline (no public S3 buckets, no unencrypted volumes, default security groups closed), checked automatically each day. (CC7.1)
- Drift from the baseline creates an alert and a ticket.

### 3.5 Encryption
- Data at rest in RDS, S3, and EBS is encrypted with AWS KMS keys. (CC6.1)
- All external traffic uses TLS 1.2 or higher. Internal traffic between services in production is encrypted. (CC6.7)
- KMS keys are rotated automatically each year. Only the platform team can manage keys.
- Secrets (API keys, database passwords) live in AWS Secrets Manager, never in source code. Secret scanning runs on every push to GitHub.

### 3.6 Endpoint protection
- Company laptops are managed by MDM, which enforces encryption, screen lock, OS updates within 14 days of release, and endpoint protection software. (CC6.8)
- The platform team reviews the MDM compliance report each month and follows up on non-compliant devices.

### 3.7 Network security
- Production systems sit in private subnets. Only the load balancer accepts internet traffic. (CC6.6)
- A web application firewall protects the public endpoints.

## 4. Exceptions and enforcement

See the Information Security Policy.

## 5. Revision history

| Version | Date | Author | Change |
|---|---|---|---|
| 1.0 | Day 15 | J. Barnwell | First draft |
