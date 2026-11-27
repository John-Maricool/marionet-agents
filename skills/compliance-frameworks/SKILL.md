---
name: compliance-frameworks
description: Practical guide to security compliance for small software companies — SOC 2, ISO 27001 and PCI DSS basics, the core controls they share, evidence collection, and honest answers to client security questionnaires. Use for gap assessments, policies and questionnaires.
---

# Security compliance frameworks

Not legal or audit advice. Certifications are granted by independent auditors or certification bodies, never self-declared.

## The frameworks in one line each
- **SOC 2** (AICPA): an auditor's report on controls against the Trust Services Criteria (security is required; availability, confidentiality, processing integrity and privacy are optional). **Type I** = controls designed at a point in time; **Type II** = controls operating over a period (often 3–12 months).
- **ISO/IEC 27001**: a certifiable information security management system (ISMS) with risk assessment, a Statement of Applicability, and Annex A controls; certified by an accredited body with yearly surveillance audits.
- **PCI DSS**: rules for anyone handling card data. Using a provider's hosted checkout or SDK so card numbers never touch your systems keeps your scope (and self-assessment questionnaire) small. Check the current version and which SAQ applies.
- **Data protection law** (NDPA, GDPR) is legal, not a security framework: hand off to privacy-regulatory-counsel.

## Core controls most frameworks share
| Area | Small-team version |
| --- | --- |
| Access | SSO or unique accounts, MFA everywhere, least privilege, quarterly access review, offboarding checklist |
| Devices | Disk encryption, screen lock, OS updates, no shared accounts |
| Code and change | Pull requests with review, protected main branch, CI tests, dependency scanning |
| Secrets | Secret manager, no secrets in repos, rotation after leaks |
| Data | Encryption in transit and at rest, backups with tested restores, data retention rules |
| Vendors | List of vendors handling data, their security reports or terms on file |
| Incidents | Written incident response plan, contact list, post-incident review |
| Policies | Short written policies the team actually follows, reviewed yearly |

## Evidence
For each control in place keep proof: screenshots of settings, exports of access lists, CI configs, signed policies, restore-test records. A control without evidence counts as missing.

## Questionnaires
- Answer truthfully: "Yes" (with evidence), "Partially", "No", or "Planned by <date>". Never "Yes" for something not done.
- Reuse a maintained answer library; note the date each answer was last checked.

## Gap assessment format
Framework · Controls in place (with evidence) · Gaps · Remediation plan (owner, date) · Evidence needed.
