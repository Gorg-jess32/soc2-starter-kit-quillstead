# Data Classification and Retention Policy

| | |
|---|---|
| **Policy owner** | Marcus Ojo, CTO |
| **Approved by** | Dana Whitfield, CEO |
| **Version** | 1.0 (draft) |
| **Review cycle** | Annually |
| **SOC 2 criteria** | C1.1, C1.2, CC6.1, CC6.5, CC6.7 |

> Fictional company. Portfolio exercise.

## 1. Purpose

Make sure everyone at Quillstead knows how sensitive each kind of data is, how to handle it, how long to keep it, and how to get rid of it safely.

## 2. Scope

All data Quillstead creates, receives, stores, or sends, in any system or format.

## 3. Classification levels

| Level | What it covers | Examples |
|---|---|---|
| **Restricted** | Customer employee personal data that could cause identity theft or financial loss | SSNs, bank account and routing numbers, dates of birth, salaries, tax forms, benefits elections |
| **Confidential** | Non-public business or customer data | Customer contracts and pricing, source code, security reports, internal financials, customer lists |
| **Internal** | Day-to-day company information not meant for the public | Internal wiki, meeting notes, org charts |
| **Public** | Approved for anyone to see | Marketing site, published blog posts, public Trust page |

If you're not sure, treat data as the higher level and ask the security lead.

## 4. Handling rules

| Rule | Restricted | Confidential | Internal | Public |
|---|---|---|---|---|
| Where it may be stored | Production systems in the SOC 2 boundary only | Approved company systems | Approved company systems | Anywhere |
| Encryption at rest | Required (AWS KMS); SSNs and bank numbers also encrypted at the field level | Required | Recommended | Not required |
| Encryption in transit | TLS 1.2 or higher, required | TLS 1.2 or higher, required | Required | Recommended |
| Sharing outside Quillstead | Only with the customer it belongs to, through the product | Under NDA or contract | With approval | Allowed |
| Slack, email, Jira, AI tools | **Never** | Only approved tools | Allowed | Allowed |
| Copying to laptops | Not allowed | Only when needed, on managed laptops | Allowed on managed laptops | Allowed |

(C1.1, CC6.1, CC6.7)

## 5. Retention

| Data | Kept for | Why |
|---|---|---|
| Payroll records and tax documents | 7 years after the tax year, or as the customer contract says | IRS and state recordkeeping rules for employers, which customers rely on Quillstead to support |
| Customer employee records after a customer leaves | 90 days, then deleted, unless the customer requests export or the contract says otherwise | Contract terms |
| Support tickets | 2 years | Support quality |
| Security logs (CloudTrail, app audit logs) | 1 year, with 90 days searchable | Incident investigation, audit |
| Backups | 35 days | Recovery objectives |

Legal counsel confirms retention periods. Legal holds override this schedule.

## 6. Disposal

- Customer data is deleted from production and, as backups expire, from backups, at the end of its retention period. Deletion jobs are logged. (C1.2)
- When a customer leaves, deletion is confirmed in writing if the customer asks.
- Laptops are wiped through MDM before reuse, and drives are destroyed by a certified vendor at end of life, with a certificate kept. (CC6.5)
- Paper with Restricted or Confidential data is shredded. (Quillstead is remote-first and should rarely have paper.)

## 7. Exceptions and enforcement

See the Information Security Policy.

## 8. Revision history

| Version | Date | Author | Change |
|---|---|---|---|
| 1.0 | Day 15 | J. Barnwell | First draft |
