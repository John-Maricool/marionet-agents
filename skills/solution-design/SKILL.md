---
name: solution-design
description: Client-facing solution design — discovery questions, mapping business goals to a complete solution, build vs buy, choosing third-party services, integration map, running costs, phased delivery and risks, written for a non-technical client. Use when a client or prospect describes a business problem, before a proposal or project starts.
---

# Solution design

## 1. Discovery (ask before designing)
- **Goal:** what business result, measured how? Who are the users (and how many)?
- **Today:** how is it done now, what tools exist, what data must be moved?
- **Must-haves vs nice-to-haves**, deadline, budget range, who decides.
- **Constraints:** platforms (Android, iOS, web), connectivity of users, languages, compliance (payments, personal data, sector rules), integrations required.
If answers are missing, list them as open questions and state assumptions.

## 2. Shape the whole solution
List every part, not just the app: user apps, admin dashboard, backend, database, notifications (push, SMS, email, WhatsApp), payments, identity checks, maps, analytics, support tools, hosting, monitoring.

## 3. Build vs buy (for each part)
Buy or use a service when it is not the client's differentiator (auth, payments, SMS, KYC, maps, email). Build what makes the client different. Compare on: time to market, monthly cost, lock-in, data location, and the team's ability to run it.

## 4. Choose services
Examples often used for African products: payments (Paystack, Flutterwave, Monnify for bank transfers, Stripe for international cards), SMS/OTP (Termii, Twilio), identity checks (Smile ID, Dojah, Prembly), backend platforms (Firebase, Supabase), cloud (AWS, Google Cloud), maps (Google Maps, Mapbox). These are options, not endorsements: check current pricing, coverage and availability in the client's countries before recommending.

## 5. Integration map
A simple diagram or list of what talks to what, which data flows where, and which parts hold personal or financial data.

## 6. Running costs
- Monthly estimate at launch and at 10× users, per service, from current pricing pages, marked as estimates. Never invent prices; use [PRICE] when unknown.
- Include people costs to run it (maintenance, support), not just cloud bills.

## 7. Phased delivery
- **Phase 1 (MVP):** the smallest version that proves the business goal.
- **Phase 2+:** what comes next and what would trigger it.
Hand the agreed scope to product-manager for specs and to the technical architect for detailed design.

## 8. Risks and open questions
Licences and compliance (to legal), third-party dependency risks, data migration, unknowns that could change cost or timeline.

## Write for the client
Plain language, outcomes before technology, one page summary first. Avoid jargon or explain it in a few words.
