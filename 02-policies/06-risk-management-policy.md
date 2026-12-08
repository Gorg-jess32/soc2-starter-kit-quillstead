# Risk Management Policy

| | |
|---|---|
| **Policy owner** | Marcus Ojo, CTO |
| **Approved by** | Dana Whitfield, CEO |
| **Version** | 1.0 (draft) |
| **Review cycle** | Annually |
| **SOC 2 criteria** | CC3.1, CC3.2, CC3.3, CC3.4, CC4.1, CC4.2, CC9.1 |

> Fictional company. Portfolio exercise.

## 1. Purpose

Give Quillstead a repeatable way to find, rank, and deal with risks to its systems, customer data, and ability to run payroll on time.

## 2. Scope

Risks to the confidentiality, integrity, and availability of Quillstead People Cloud and the data in it, including risks from vendors, fraud, and changes to the business.

## 3. Policy statements

### 3.1 Objectives
Quillstead's security objectives are set out in the Information Security Policy and the customer commitments in the Master Services Agreement (including 99.9% availability and confidentiality of employee data). Risks are judged against these objectives. (CC3.1)

### 3.2 Risk assessment
- The security lead runs a formal risk assessment **at least once a year** and when something big changes: a new product line, a major architecture change, an acquisition, or a SEV 1 incident. (CC3.2, CC3.4)
- The assessment considers:
  - Threats to systems and data (external attackers, insider misuse, human error)
  - **Fraud risk**, including payroll diversion fraud, fake direct-deposit changes, and misuse of support access (CC3.3)
  - Vendor and subservice organization risk (CC9.2)
  - Business disruption risk, including outages near pay dates (CC9.1)

### 3.3 Scoring
Each risk gets a **likelihood** (1 to 5) and an **impact** (1 to 5). Risk score = likelihood × impact.

| Score | Rating | Treatment needed |
|---|---|---|
| 15 to 25 | High | Treatment plan within 30 days; CEO must sign any acceptance |
| 8 to 14 | Medium | Treatment plan within 90 days; security lead may accept |
| 1 to 7 | Low | Monitor; may be accepted by the risk owner |

### 3.4 Treatment
Each risk is given an owner and one of these treatments: **mitigate** (add or improve a control), **transfer** (insurance or contract), **avoid** (stop the activity), or **accept** (with sign-off at the level above). Treatments are tracked in the risk register.

### 3.5 Risk register
The risk register lists each risk, its score, owner, treatment, linked controls, and status. It is reviewed at the quarterly leadership security review.

### 3.6 Monitoring controls
- Control owners confirm their controls are working, and the security lead checks a sample each quarter. (CC4.1)
- Control failures and gaps are logged and tracked to closure. Significant failures are reported to the CEO. (CC4.2)

### 3.7 Insurance
Quillstead keeps cyber liability insurance, reviewed each year against the risk assessment. (CC9.1)

## 4. Exceptions and enforcement

See the Information Security Policy.

## 5. Revision history

| Version | Date | Author | Change |
|---|---|---|---|
| 1.0 | Day 15 | J. Barnwell | First draft |
