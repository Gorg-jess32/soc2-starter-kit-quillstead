# Incident Response Policy

| | |
|---|---|
| **Policy owner** | Marcus Ojo, CTO |
| **Approved by** | Dana Whitfield, CEO |
| **Version** | 1.0 (draft) |
| **Review cycle** | Annually, and after every Severity 1 incident |
| **SOC 2 criteria** | CC7.3, CC7.4, CC7.5, CC2.3 |

> Fictional company. Portfolio exercise.

## 1. Purpose

Make sure Quillstead spots, contains, and recovers from security incidents quickly, tells the right people on time, and learns from every incident.

## 2. Scope

Any event that threatens the confidentiality, integrity, or availability of Quillstead systems or customer data. Examples: a stolen laptop, a phished account, a leaked credential, a pay stub sent to the wrong person, a platform outage on a pay date.

## 3. Roles

| Role | Who | Does what |
|---|---|---|
| **Incident commander** | Security lead or on-call engineering lead | Runs the response, makes decisions, keeps the timeline |
| **Technical lead** | Assigned by commander | Investigates and contains |
| **Communications lead** | Head of Customer Success | Drafts customer and external messages |
| **Executive** | CEO | Approves customer and regulator notifications |
| **Legal counsel** | Outside counsel | Advises on notification duties |

## 4. Severity levels

| Severity | Description | Example | Response starts within |
|---|---|---|---|
| **SEV 1** | Confirmed exposure of customer employee data, or payroll unable to run on a pay date | Database exposed to internet; outage on pay day | 15 minutes, 24/7 |
| **SEV 2** | Likely compromise or major degradation, no confirmed data exposure | Phished admin account; partial outage | 1 hour |
| **SEV 3** | Limited, contained issue | Lost encrypted laptop; single mis-sent document | 1 business day |

## 5. Response process

1. **Report.** Anyone who suspects an incident reports it right away in `#security` or by paging on-call. Customers report to security@quillstead.example.
2. **Triage.** The on-call person opens an incident ticket, assigns a severity, and names an incident commander.
3. **Contain.** Stop the damage: disable accounts, rotate credentials, isolate systems, wipe devices.
4. **Investigate.** Find out what happened, what data was involved, and whose. Preserve logs.
5. **Eradicate and recover.** Remove the cause and restore normal service from known-good state.
6. **Notify.** See section 6.
7. **Review.** Every SEV 1 and SEV 2 gets a written, blameless post-incident review within 10 business days. Actions from the review are tracked to closure in Jira. (CC7.5)

All steps, decisions, and times are recorded in the incident ticket. (CC7.4)

## 6. Notification

- **Customers:** affected employer customers are notified without undue delay, and within the timeframe in their contract (72 hours from confirmation for standard contracts). The CEO approves the message. (CC2.3)
- **Individuals and regulators:** Quillstead is a processor; the employer customer usually notifies its employees. Quillstead supports customers with the facts they need. Legal counsel confirms any direct duties under state breach-notification laws.
- **Subservice organizations:** the bank partner is notified if money-movement systems are involved.

## 7. Testing

The incident response plan is tested at least once a year with a tabletop exercise. Results and follow-ups are recorded. (CC7.5)

## 8. Exceptions and enforcement

See the Information Security Policy.

## 9. Revision history

| Version | Date | Author | Change |
|---|---|---|---|
| 1.0 | Day 15 | J. Barnwell | First draft |
