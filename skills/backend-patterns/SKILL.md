---
name: backend-patterns
description: Building backend services that hold up in production — layers, validation, typed errors, configuration, auth and object-level checks, database pooling and transactions, idempotency, caching, background jobs, outbound calls and webhooks, logging, health checks, graceful shutdown and tests. Use when building or reviewing a backend service (Node.js, Python, Go or similar).
---

# Backend patterns

## Structure
- Layers: routes/controllers (HTTP only) → services (business rules) → repositories (database). Business rules never live in route handlers.
- Pass dependencies in (database, clients, clock) instead of importing globals, so tests can replace them.
- Validate every request at the edge with a schema (for example Zod, Joi, Pydantic) and reject unknown fields on writes.

## Errors
- Throw typed errors (NotFound, Validation, Conflict, Forbidden) from services; one global handler maps them to the API's single error shape and status code.
- Never leak stack traces, SQL or internal IDs to clients; log them with the request ID instead.

## Configuration and secrets
Read configuration from the environment, validate it at start-up and refuse to start if something is missing. Secrets never go in code, logs or error messages.

## Auth
- Hash passwords with a slow algorithm (argon2 or bcrypt). Short-lived access tokens with refresh tokens that can be revoked.
- Check permission on **every object**, not only on the route: user A must not read user B's order by changing an ID.
- Rate-limit sign-in, OTP and password-reset routes. CORS allows listed origins only, never `*` with credentials.

## Database
- Use a connection pool; set statement timeouts.
- Wrap multi-step writes in a transaction. Avoid N+1 queries (load related rows in one query).
- Schema changes go through migrations that are safe to run while the old version is still serving.

## Money and retries
Anything that moves money or sends messages takes an idempotency key; repeating the request returns the first result instead of doing it twice. Store amounts as integers in the smallest unit.

## Caching
Cache-aside with a TTL; decide how each cached value is invalidated before adding it. Never cache per-user data under a shared key.

## Background jobs
Slow or retryable work (emails, webhooks, reports) goes to a queue. Jobs are idempotent, retried with backoff and a limit, and failures land in a dead-letter list someone checks.

## Outbound calls and webhooks
Every outbound HTTP call has a timeout, limited retries with backoff, and handles the other service being down. Incoming webhooks: verify the signature, store the event, answer fast, process in a job, and ignore duplicates.

## Operations
- Structured logs (JSON) with a request ID on every line; no passwords, tokens or full card numbers.
- `/health` (process is up) and `/ready` (database and dependencies reachable).
- Graceful shutdown: stop accepting requests, finish in-flight work, close the pool.
- Compression and pagination for large responses.

## Tests
Unit-test services with fakes; integration-test routes against a real database (for example in a container); cover permission checks and error paths, not just the happy path.

*Ideas adapted from wshobson/agents nodejs-backend-patterns (MIT), rewritten for this library.*

## Checklist
- [ ] Validation at the edge; typed errors mapped to one error shape
- [ ] Config validated at start; no secrets in code or logs
- [ ] Object-level permission checks; sensitive routes rate-limited
- [ ] Transactions for multi-step writes; idempotency for money and messages
- [ ] Timeouts and retries on outbound calls; webhooks verified and de-duplicated
- [ ] Health and readiness checks, graceful shutdown, tests for permissions and errors
