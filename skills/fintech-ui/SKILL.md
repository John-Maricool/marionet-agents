---
name: fintech-ui
description: UI and UX patterns for fintech and payment apps — balances, money formatting, transfers with confirmation, transaction states, PIN and biometrics, KYC onboarding, receipts and money-related errors. Use when designing or building wallets, banking, payments, lending or savings screens.
---

# Fintech UI

People are nervous about money. Every screen should answer: how much, to whom, what happens next, and is my money safe.

## Money formatting
- Show the currency symbol and thousands separators: **₦250,000.00**. Use the user's locale; decide one rule for kobo (always show or hide when zero) and stick to it.
- Tabular figures so amounts line up; right-align amounts in lists.
- Credits and debits distinguished by sign and wording ("+₦5,000 received", "−₦2,000 sent"), not by colour alone.
- Never round in a way that changes what the user pays.

## Balances
- Large and clear on the home screen, with a **hide/show** toggle that remembers the choice.
- Show when it was last updated if it can be stale; pull to refresh.

## Transfers and payments
1. Amount entry with a numeric keypad and a visible fee before confirming.
2. Recipient with **name confirmation** (resolved account name) before money moves.
3. **Review screen**: amount, fee, total, recipient name and bank, narration. One clear "Confirm" action.
4. Authorise with PIN or biometrics.
5. Result screen: success with reference, or a clear pending/failed message and what to do next.
- Prevent double submission; keep the confirm button disabled while processing.

## Transaction states
Design every state: **pending**, **successful**, **failed**, **reversed**, **refunded**. Pending never looks like success. Failed says whether money left the account and when it will return.

## Security that feels safe, not scary
- PIN entry with masked dots and a numeric pad; biometrics as a shortcut with PIN fallback.
- Auto-lock after inactivity; block screenshots on balance, card and PIN screens where the platform allows.
- Mask account and card numbers (•••• 4821); reveal on explicit tap with re-authentication.
- Explain security steps in one short line ("We'll ask for your PIN to keep your money safe").

## Onboarding and KYC
- Explain why each item is needed (BVN, NIN, selfie) before asking. One step per screen, a progress indicator, save-and-resume.
- Camera screens with framing guides and clear retake; plan for failed verification with a human support path.

## Receipts and history
- Shareable receipt (image or PDF) with reference, date and time, amounts, parties, status.
- History grouped by date, searchable and filterable by type and status.

## Errors about money
- Plain language, no codes alone: "Transfer failed. Your ₦5,000 was not deducted." or "Pending. If it fails, ₦5,000 returns to your wallet within 24 hours." Only state timelines the product actually guarantees.
- Always give the next step: retry, contact support (with reference), or wait.

## Checklist
- [ ] Fee and total shown before confirmation
- [ ] PIN or biometric comes after the review screen and before money moves
- [ ] Confirm is disabled while processing so a double tap cannot send twice
- [ ] Recipient name confirmed before sending
- [ ] Every transaction state designed; pending never looks successful
- [ ] Hide balance, masking, auto-lock and screenshot protection considered
- [ ] Error messages say what happened to the money
