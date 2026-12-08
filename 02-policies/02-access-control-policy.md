# Access Control Policy

| | |
|---|---|
| **Policy owner** | Leo Castellanos, Platform Engineering Lead |
| **Approved by** | Dana Whitfield, CEO |
| **Version** | 1.0 (draft) |
| **Review cycle** | Annually |
| **SOC 2 criteria** | CC6.1, CC6.2, CC6.3, CC6.6, CC6.7 |

> Fictional company. Portfolio exercise.

## 1. Purpose

Make sure only the right people have access to Quillstead systems and customer data, with only the access they need, for only as long as they need it.

## 2. Scope

All Quillstead systems in the SOC 2 boundary: AWS, GitHub, Google Workspace, Datadog, PagerDuty, Zendesk, Slack, Jira, and Quillstead People Cloud's own admin console.

## 3. Policy statements

### 3.1 Principles
- **Least privilege.** People get the minimum access their job needs.
- **Unique accounts.** Every person uses their own account. Shared accounts are not allowed, except service accounts that are documented, owned by a named person, and cannot log in interactively.
- **Separation of duties.** The person who writes a code change cannot be the only approver of that change into production.

### 3.2 Authentication
- All in-scope systems use single sign-on through Google Workspace where the system supports it. (CC6.1)
- Multi-factor authentication is required for Google Workspace, AWS, and GitHub. Phishing-resistant methods (security keys or passkeys) are required for anyone with production AWS access. (CC6.1)
- Where SSO is not possible, passwords must be at least 14 characters, unique, and stored in the company password manager.

### 3.3 Granting access (joiners)
- Access is requested through a ticket and approved by the person's manager. Production and customer-data access also needs approval from the system owner. (CC6.2)
- Standard access for each role is defined in the role access matrix, kept by the platform lead.
- Production database access is not standing. Engineers request time-limited access (no more than 8 hours) through the break-glass process, which is logged.

### 3.4 Changing access (movers)
- When someone changes roles, their manager reviews their access within 5 business days and removes anything the new role doesn't need. (CC6.2)

### 3.5 Removing access (leavers)
- People Operations notifies the platform team on or before a person's last day. (CC6.2)
- Access to Google Workspace (and through it, all SSO apps) is removed within 24 hours of the end of employment or contract. Access to any system not behind SSO is removed within 3 business days.
- For involuntary terminations, access is removed at or before the time the person is told.

### 3.6 Access reviews
- System owners review all user access to AWS, GitHub, Google Workspace admin roles, and the People Cloud admin console every quarter. (CC6.3)
- The review confirms each account still belongs to a current person and their access is still needed. Changes are made within 5 business days and recorded.

### 3.7 Privileged access
- Administrator roles in AWS, Google Workspace, and GitHub are limited to named people listed in the privileged access register. No more than 4 people hold AWS administrator access.
- Root and break-glass credentials are stored in a sealed vault entry with access alerts.

### 3.8 Network access
- Production databases are not reachable from the internet. Access goes through a bastion or AWS Systems Manager session with logging. (CC6.6)
- Security groups and network rules are defined in code and reviewed through change management.

### 3.9 Customer data in the product
- Quillstead support staff can view a customer's account only through the audited support-access feature, which records who looked at what and when. (CC6.1, C1.1)

## 4. Exceptions and enforcement

See the Information Security Policy.

## 5. Revision history

| Version | Date | Author | Change |
|---|---|---|---|
| 1.0 | Day 15 | J. Barnwell | First draft |
