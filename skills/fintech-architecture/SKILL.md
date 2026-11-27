---
name: fintech-architecture
description: Backend architecture for money — double-entry ledgers, balances, idempotency, transaction states, provider integration, reconciliation, audit trails and data protection. Use when designing wallets, payments, payouts, lending, savings or any system that stores or moves money.
---

# Fintech architecture

Not regulatory advice. Licensing and compliance questions go to privacy-regulatory-counsel and a qualified lawyer.

## Ledger first
- Use a **double-entry ledger**: every movement is a transaction with at least two entries (debit and credit) that sum to zero.
- Entries are **append-only**. Never edit or delete; correct mistakes with a reversing transaction.
- Balances are derived from entries (or a balance table updated in the same database transaction as the entries, and checked against them).
- Amounts are integers in the smallest unit with a currency code; one currency per account.

## Accounts
- User wallets, plus internal accounts: provider clearing (money in transit with Paystack, Flutterwave, a bank), fees revenue, and suspense (unmatched items).
- Pending money is tracked explicitly (holds), not mixed into available balance.

## Transaction lifecycle
States such as `initiated → pending → successful | failed | reversed`, with timestamps and who or what changed each state. Moving money out happens only after the hold is placed and checks pass.

## Idempotency and concurrency
- Every money-moving request carries an idempotency key; repeats return the original result.
- Prevent double spending with row locks or atomic conditional updates on the balance in the same transaction as the ledger entries.
- Webhooks and provider callbacks are deduplicated by provider reference.

## Providers
- Treat providers as unreliable: time out, retry safely, and verify results by querying the provider, not only trusting callbacks.
- Keep a provider-agnostic interface so a second provider can be added for failover.

## Reconciliation
- Daily (or more often) compare your ledger with provider and bank settlement reports.
- Unmatched items go to a suspense account and a review queue; never silently "fix" balances.

## Audit and security
- Audit log for every sensitive action (who, what, when, from where), stored separately and append-only.
- Maker-checker (two people) for manual adjustments and large payouts.
- Encrypt personal and financial data, restrict access by role, and keep it only as long as needed.

## Reporting
- Reports read from replicas or a warehouse, never from locking queries on the live ledger.

## Design checklist
- [ ] Double-entry, append-only ledger with integer amounts
- [ ] Holds for pending money; clear transaction states
- [ ] Idempotency keys and concurrency control on balances
- [ ] Provider verification and webhook deduplication
- [ ] Reconciliation with suspense handling
- [ ] Audit log and maker-checker for manual changes
