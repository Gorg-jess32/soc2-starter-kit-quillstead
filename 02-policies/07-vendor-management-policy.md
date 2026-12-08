# Vendor Management Policy

| | |
|---|---|
| **Policy owner** | Owen Pratt, Finance and Operations Manager |
| **Approved by** | Dana Whitfield, CEO |
| **Version** | 1.0 (draft) |
| **Review cycle** | Annually |
| **SOC 2 criteria** | CC9.2, CC3.2 |

> Fictional company. Portfolio exercise.

## 1. Purpose

Make sure the vendors Quillstead relies on protect Quillstead and customer data to the same standard Quillstead promises its own customers.

## 2. Scope

Any third party that stores, processes, or can access Quillstead or customer data, or that Quillstead People Cloud depends on to run.

## 3. Policy statements

### 3.1 Vendor inventory
Finance and Operations keeps a vendor inventory listing each vendor, what it does, what data it can access, its risk tier, contract dates, and the internal owner. (CC9.2)

### 3.2 Risk tiers

| Tier | Definition | Examples |
|---|---|---|
| **Critical** | Stores or processes customer employee data, or People Cloud cannot run without it | AWS, ACH bank partner, Zendesk |
| **High** | Can reach internal systems or source code | GitHub, Datadog, Google Workspace |
| **Low** | No access to sensitive data or systems | Office supplies, design tools |

### 3.3 Before signing
Before a new critical or high vendor gets data or system access:
- The vendor owner completes a security review. For critical vendors, this means getting a current SOC 2 Type 2 report (or ISO 27001 certificate) and reading the exceptions and complementary user entity controls. Where neither exists, the vendor completes a security questionnaire.
- The contract includes confidentiality terms, security obligations, breach notification within 72 hours or less, and the right to end the contract for a security failure. Critical vendors handling customer employee data sign a data processing agreement.
- The security lead approves.

### 3.4 Ongoing review
- Critical vendors are reviewed **every year**: get the latest SOC report, check for new exceptions, and confirm Quillstead is doing its part of any complementary user entity controls. (CC9.2)
- High vendors are reviewed every two years.
- Reviews are recorded in the vendor inventory.

### 3.5 Subservice organizations
AWS and the ACH bank partner are carved out of Quillstead's SOC 2 report as subservice organizations. Their SOC reports are reviewed every year, and the complementary subservice organization controls Quillstead relies on are listed in the system description.

### 3.6 Offboarding vendors
When a vendor relationship ends, the owner removes its access, confirms Quillstead data is returned or destroyed (with written confirmation for critical vendors), and updates the inventory.

## 4. Exceptions and enforcement

See the Information Security Policy.

## 5. Revision history

| Version | Date | Author | Change |
|---|---|---|---|
| 1.0 | Day 15 | J. Barnwell | First draft |
