# Business Continuity and Disaster Recovery Policy

| | |
|---|---|
| **Policy owner** | Leo Castellanos, Platform Engineering Lead |
| **Approved by** | Dana Whitfield, CEO |
| **Version** | 1.0 (draft) |
| **Review cycle** | Annually |
| **SOC 2 criteria** | A1.1, A1.2, A1.3, CC7.5, CC9.1 |

> Fictional company. Portfolio exercise.

## 1. Purpose

Make sure Quillstead can keep running payroll for its customers, or get back to running it fast, when something goes wrong: a cloud region outage, a deleted database, ransomware, or losing a key person.

## 2. Scope

Quillstead People Cloud production systems and the business processes that run payroll, support customers, and move money.

## 3. Recovery objectives

| System | Recovery time objective (RTO) | Recovery point objective (RPO) |
|---|---|---|
| Payroll processing and People Cloud app | 4 hours | 1 hour |
| Pay stub and tax document storage (S3) | 24 hours | 24 hours |
| Internal tools (Slack, Jira) | Vendor-dependent | Vendor-dependent |

**Pay-date rule:** In the 48 hours before a customer pay date, any outage affecting payroll processing is treated as SEV 1 under the Incident Response Policy.

## 4. Policy statements

### 4.1 Capacity
- The platform team monitors CPU, memory, database storage, and queue depth in Datadog, with alerts set before limits are reached. (A1.1)
- Capacity is reviewed each quarter and before known peaks (year-end W-2 season, the first payroll of January).

### 4.2 Backups
- Production databases use RDS automated backups with point-in-time recovery, kept for 35 days. (A1.2)
- Snapshots are copied to us-west-2 daily, encrypted, in a separate AWS account with restricted access, so a compromised production account cannot delete them.
- S3 buckets with customer documents use versioning and cross-region replication.
- Backup jobs are monitored. Failures alert the on-call engineer.

### 4.3 Restore testing
- A full database restore is tested **at least every quarter**. The test confirms data is complete and records how long the restore took against the RTO. (A1.3)
- Failed or slow tests are logged and fixed.

### 4.4 Disaster recovery plan
- The platform team keeps a written disaster recovery runbook covering: failing over to us-west-2, restoring from backup, rotating credentials after a compromise, and the order to bring services back.
- The runbook is tested with at least one exercise a year, either a live failover in a test environment or a tabletop. (A1.3)

### 4.5 Business continuity
- Quillstead is remote-first, so loss of an office has little impact. The main continuity risks are key people and key vendors.
- Critical knowledge (deploy process, bank partner integration, payroll tax filing calendar) is documented so no single person is required to run it.
- If the ACH bank partner has an outage, Payroll Operations follows the manual contingency procedure agreed with the bank and notifies affected customers.

### 4.6 Availability commitments
The 99.9% monthly availability target is measured with external uptime checks in Datadog and reported to leadership monthly.

## 5. Exceptions and enforcement

See the Information Security Policy.

## 6. Revision history

| Version | Date | Author | Change |
|---|---|---|---|
| 1.0 | Day 15 | J. Barnwell | First draft |
