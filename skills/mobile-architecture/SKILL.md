---
name: mobile-architecture
description: Architecture for serious mobile products — layered app structure, offline-first data and sync, multi-app platforms with shared code, real-time features, API versioning for old app versions, and release safety. Use when designing a mobile app or platform, or reviewing one.
---

# Mobile architecture

## App structure
- Layers: presentation (screens, state) → domain (use cases, entities) → data (repositories, API clients, local database). Dependencies point inwards.
- Organise by feature (auth, orders, payments), each with its own layers, rather than one giant layer folder.
- Dependency injection so repositories can be faked in tests.

## Offline-first and sync
- Decide per feature: online-only, cache-then-network, or offline-first.
- Offline-first: the local database is what the UI reads (for example Drift/sqflite in Flutter, Room on Android, SwiftData/Core Data on iOS); the network updates it.
- Writes made offline go into a queue with idempotency keys and are replayed when online.
- Conflict rules decided in advance: server wins for money and stock; last-write-wins or merge for user content.

## Multi-app platforms (customer, vendor, rider, admin)
- One repository with shared packages: design system, API client and models, auth, utilities. Each app adds only its own features. (Flutter: a monorepo with packages, managed with a tool such as Melos.)
- A shared backend with role-based access; each app gets only the endpoints and data its role needs.
- Shared code must not leak one role's permissions into another app.

## Real-time features
- Live tracking and chat over WebSockets (or a managed real-time service), with reconnect, backoff and resume from last event.
- Location updates batched and throttled to save battery and data; background location only where truly needed.
- Push notifications for events when the app is closed; tapping opens the exact screen (deep link).

## Old app versions in the wild
- Users don't update quickly. APIs stay backward compatible; version endpoints when breaking changes are unavoidable.
- A minimum-supported-version check with soft and forced update screens.
- Remote config and feature flags to switch features off without a store release.

## Security
- Tokens in secure storage; short-lived access tokens with refresh; certificate pinning for high-risk apps with a rotation plan.
- The server enforces all business rules; the app is never trusted for prices, balances or permissions.

## Quality and release
- Crash reporting and performance monitoring from day one.
- CI builds all apps on each change; staged rollouts; build numbers tied to git tags.

## Decision checklist
- [ ] Offline behaviour decided per feature
- [ ] Shared packages defined for multi-app products
- [ ] API compatibility and forced-update plan
- [ ] Real-time transport, reconnect and battery impact considered
- [ ] Server is the source of truth for anything about money or permissions
