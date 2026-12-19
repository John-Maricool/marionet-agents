---
name: mobile-ui-patterns
description: Mobile interface conventions for iOS and Android — navigation, gestures, safe areas, touch targets, keyboards and forms, sheets and dialogs, haptics, loading and offline states, and design for low-end phones. Use when designing or building any mobile app screen.
---

# Mobile UI patterns

## Navigation
- Bottom navigation (tab bar) for 3–5 top-level sections; the current tab is always visible.
- Push navigation for drilling into details; modals and sheets for short focused tasks.
- Respect platform back behaviour: Android system back and predictive back; iOS swipe from the left edge. Never trap the user.

## Layout
- Respect safe areas (notches, home indicator, status bar).
- Thumb zone: put primary actions at the bottom on large phones.
- Touch targets at least 48×48 dp (Android) / 44×44 pt (iOS), with spacing between them.

## Platform differences worth honouring
| | Android | iOS |
| --- | --- | --- |
| Back | System back button/gesture | Back button and edge swipe |
| Dialogs | Material dialogs | Alerts and action sheets |
| Date/time | Material pickers | Wheel or inline pickers |
| Typography | Roboto (or brand font) | SF Pro (or brand font) with Dynamic Type |
Cross-platform apps can share most UI; adapt where users have strong habits (back, dialogs, pickers, switches).

## Reach and input
- Put the primary action where thumbs reach: the bottom third of the screen (bottom buttons, bottom sheets), not the top corners.
- Offer choices to tap instead of typing where the options are known (chips, lists with icons), with "Other" to type.
- Search never opens blank: show recent searches, popular items or suggestions.
- Adapt to the user: guidance for first-time users, shortcuts and progress for returning ones, density for power users.

## Forms and keyboards
- Correct keyboard type (number pad for amounts and OTPs, email keyboard, phone keyboard).
- Autofill for OTPs, addresses and passwords; "next" moves to the next field.
- Inline validation after the user leaves a field; keep the submit button visible above the keyboard.

## Sheets, dialogs and toasts
- Bottom sheets for options and quick actions; dialogs only for decisions that need attention.
- Destructive actions confirm and name what will be lost; offer undo where possible instead.
- Snackbars/toasts for brief feedback, with an action when undo is possible.

## Loading, empty, error, offline
- Skeletons for content, spinners only for short actions.
- Every screen designs its empty state with a next step.
- Offline: show cached content with a clear banner; queue actions when possible.
- Anything sent for review (ID documents, KYC, listings, applications) has pending, approved and rejected states; rejected says why and lets the user fix and resubmit only the rejected item.

## Feedback
- Visual pressed states on every tappable element; subtle haptics for important confirmations (not every tap).
- Pull to refresh on lists that change.

## Low-end phones and slow networks
- Small images, lazy loading, few heavy animations; test on a low-RAM Android device.
- Keep the first screen useful within a couple of seconds on a slow connection.

## Accessibility
- Screen reader labels on icons and images; logical focus order.
- Support the system text size; layouts must not break at large text.
- Do not use colour alone to carry meaning.
