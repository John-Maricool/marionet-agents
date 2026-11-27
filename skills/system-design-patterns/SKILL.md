---
name: system-design-patterns
description: Core system design for small teams that must scale safely — start simple, then caching, queues and background jobs, idempotency, consistency, rate limiting, observability and failure handling, with when each is worth it. Use when designing a backend or reviewing an architecture.
---

# System design patterns

## Start simple, grow on evidence
Default for a team of 1–5: one backend service (a modular monolith), one managed relational database, object storage for files, a managed queue or job runner, and a CDN. Split into services only when a part has very different scaling, ownership or release needs. Every added component needs a stated reason (a number or a requirement).

## Non-functional requirements first
Write them down before choosing technology: expected users and peak requests, data size and growth, latency targets, availability target, data residency and compliance, budget, team skills. If unknown, state assumptions and design for them.

## Patterns and when to use them
| Pattern | Use when | Watch out for |
| --- | --- | --- |
| **Caching** (CDN, in-memory, Redis) | Same data read far more than written | Stale data; decide expiry and invalidation up front |
| **Background jobs / queues** | Slow or retryable work (emails, webhooks, image processing) | Jobs must be idempotent; dead-letter failed jobs |
| **Idempotency keys** | Any create or payment request that can be retried | Store key + result; return the same result on repeat |
| **Outbox pattern** | Database change must reliably publish an event | Poller/relay must handle duplicates |
| **Read replicas** | Heavy reporting slows the main database | Replication lag; read-your-writes |
| **Rate limiting** | Public or login/OTP endpoints | Per user and per IP; clear 429 errors |
| **Pagination (cursor)** | Large or changing lists | Stable sort keys |
| **WebSockets / SSE** | Live tracking, chat, real-time status | Reconnect with backoff; fall back to polling |
| **Feature flags** | Risky releases, gradual rollout | Remove old flags |

## Consistency
- Keep money, inventory and anything that must never be wrong in one transactional database.
- Eventual consistency is fine for feeds, counters, search and analytics; design the UI for slight delays.

## Failure handling
- Timeouts on every outbound call; retries with backoff and jitter for idempotent calls only; circuit breakers for flaky dependencies.
- Graceful degradation: if a non-critical service fails, the core flow still works.

## Observability
- Structured logs with request IDs, metrics for latency and errors, alerts on what users feel (failed payments, error rate), error tracking for apps (crash reporting).

## Security baseline
- Authentication and authorisation on every endpoint, secrets in a secret manager, encryption in transit and at rest, least-privilege access, audit logs for sensitive actions.

## Cost
- Estimate monthly cost for the chosen design at today's and 10× load, using the providers' current pricing pages; prefer managed services that scale down to near zero for early products.
