---
name: architecture-decisions
description: Recording architecture decisions as short ADRs — context, options compared on the same criteria, the decision, consequences and when to revisit. Use when making or reviewing any significant technical choice.
---

# Architecture decisions (ADRs)

A decision is worth recording when it is expensive to reverse: database, framework, hosting, auth approach, payment provider, sync strategy, splitting a service.

## Format
```markdown
# ADR-007: Use Supabase for auth and database in the MVP
Status: Proposed | Accepted | Superseded by ADR-012
Date: 2026-11-27

## Context
What problem, constraints (team size, budget, deadline, compliance) and assumptions.

## Options considered
| Criteria | Option A | Option B | Option C |
| --- | --- | --- | --- |
| Time to build | | | |
| Monthly cost at launch / at 10x | | | |
| Team skill fit | | | |
| Lock-in and exit cost | | | |
| Security and compliance | | | |

## Decision
The choice, in one or two sentences.

## Consequences
What gets easier, what gets harder, risks accepted, follow-up tasks.

## Revisit when
A measurable trigger (for example "over 50k monthly users" or "a client needs data in-country").
```

## Rules
- Compare at most 2–3 real options on the **same** criteria.
- Mark estimates as estimates; take prices from the providers' current pricing pages.
- Record who decided and when. Don't rewrite old ADRs; supersede them.
- Keep ADRs in the repository (for example `docs/adr/`) next to the code they explain.
