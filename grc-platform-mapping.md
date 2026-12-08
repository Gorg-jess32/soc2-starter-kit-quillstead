# Loading This Kit into a GRC Automation Platform (Vanta, Drata, or similar)

> Fictional client. Portfolio exercise. Platform features change often; check the vendor's current documentation before relying on any detail here.

Quillstead has no compliance automation platform yet. This kit is built in Google Drive on purpose, so the work doesn't wait on a purchase. But the control matrix is shaped so it can move into a platform later without rework.

## Why a platform would help Quillstead

A Type 2 report needs evidence that controls ran **all through** a 6-month window, not just on audit day. Doing that by hand means someone screenshots MFA settings, exports user lists, and chases training records every quarter. Platforms like Vanta and Drata connect to systems such as AWS, GitHub, and Google Workspace and check many of those settings continuously.

## How the control matrix maps

The **GRC platform evidence** column in `03-controls/control-matrix.xlsx` sorts every control into one of three groups:

| Group | What it means | Count | Examples |
|---|---|---|---|
| **Integration-tested** | The platform can usually check this by connecting to a system Quillstead already uses | 27 | MFA enforced (AC-02), encryption at rest (OPS-01), branch protection (CHG-01), MDM compliance (OPS-04), training completion (HR-03) |
| **Document upload** | A person produces a document or record and uploads it; the platform tracks due dates | 35 | Risk assessment (RISK-01), restore test (AV-03), tabletop exercise (IR-04), vendor SOC report reviews (VEN-03) |
| **Manual attestation** | A person confirms it was done, with notes | 1 | Quarterly control testing (RISK-03) |

So about **43%** of the controls can be monitored automatically once integrations are connected. The rest still need people. A platform reminds them and stores the evidence, but does not do the work.

## Integrations Quillstead would connect first

| System | Controls it would help monitor |
|---|---|
| AWS (production, logging, and backup accounts) | OPS-01, OPS-02, OPS-03, OPS-08, OPS-09, OPS-10, AV-02, AC-06, CHG-04 |
| GitHub | CHG-01, CHG-02, CHG-03, OPS-05, OPS-06 |
| Google Workspace | AC-01, AC-02, AC-04, AC-05, AC-07 |
| MDM | OPS-04 |
| HR system or training tool | GOV-04, GOV-05, HR-01, HR-03, HR-04 |
| Datadog | AV-01, AV-05 |

## Migration steps (about one day of work)

1. **Pick the framework** (SOC 2) and select Security, Availability, and Confidentiality so the platform's control set matches the scoping memo.
2. **Connect integrations** in the order above. AWS and Google Workspace first; they cover the most controls.
3. **Map, don't import blindly.** Platforms ship their own default control library. Match each Quillstead control ID to the closest platform control using the TSC mapping column. Keep Quillstead's IDs in a custom field so the audit trail stays consistent.
4. **Upload the 10 policies.** Most platforms offer policy templates; use Quillstead's own versions instead, since they reflect real decisions (RTO of 4 hours, 24-hour offboarding, the payroll fraud alert).
5. **Assign owners** from the Owner column so reminders go to the right people.
6. **Review the first failing tests.** The first scan almost always surfaces issues the manual review missed, such as a stray IAM user or an unencrypted test bucket. Triage them in the first milestone review after go-live.

## Things a platform won't fix

- **Judgment calls**: scope, risk ratings, and Type 1 versus Type 2 stay with people.
- **Bank partner carve-out**: the platform can store the partner's SOC report, but someone still has to read the exceptions and confirm Quillstead's complementary controls.
- **False comfort**: a green dashboard means the settings it can see are correct, not that the program works. The quarterly control testing (RISK-03) still matters.
