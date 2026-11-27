---
name: test-planning
description: Risk-based test planning for web and mobile apps — mapping acceptance criteria to cases, the test pyramid, device and network matrices, payment and auth cases, test data, and flaky-test rules. Use when writing a test plan, choosing what to automate, or preparing a release.
---

# Test planning

## Start from risk
Rank features by what a failure costs: money, sign-in, data loss, privacy, then everything else. Test the top of the list first and most deeply.

## Map acceptance criteria to cases
For every acceptance criterion write at least: one **happy path**, one **failure path**, and one **edge case** (empty, maximum, boundary, duplicate, slow). A criterion with no case is a gap; say so.

## Test pyramid
- Many **unit** tests for business rules (fast, no network).
- Fewer **integration** tests for API, database and provider boundaries (use test mode and fakes).
- A small set of **end-to-end** tests for the critical journeys (sign up, sign in, checkout, core feature).
Automate what is repeated every release; keep exploratory testing for new features.

## Mobile matrix
- Devices: at least one low-end Android phone, one recent Android, the oldest supported iPhone and a recent one.
- OS versions: oldest supported and latest.
- Network: offline, slow (3G-like), flaky (drops mid-request), and airplane mode toggled during a request.
- Interruptions: app backgrounded, killed, incoming call, permission denied, rotation.

## Always-include cases
- **Payments:** success, decline, abandoned, double tap on Pay, network lost after paying, duplicate webhook, forged confirmation, amount mismatch. Test mode only.
- **Auth:** wrong password, locked account, expired token, logout everywhere, account deletion.
- **Data:** very long text, special characters and emoji, empty states, large lists.

## Test data
- Use test accounts and provider test mode. Never real customer data or real cards.
- Data needed by a test is created by the test and cleaned up after.

## Flaky tests
- A test that fails without a code change is a bug in the test. Fix it or quarantine it with an issue; never delete it silently.
- Wait for conditions, not fixed sleeps.
- Never weaken an assertion to make a test pass. If the code is wrong, write a bug report.

## Plan format
Scope (in and out) · Test cases (ID, steps, expected result, priority) · Priority · Automation status · Environments and devices · Risks not covered.
