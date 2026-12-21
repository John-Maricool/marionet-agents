---
name: frontend-quality
description: Building and reviewing web front ends — design plan before code, component structure, choosing state, UI states, interface copy, accessibility, avoiding the generated-UI look, feeling native on phones, performance, security and tests. Use when building or reviewing web UI.
---

# Front-end quality

## Plan before building (when there is no finished design)
Write a short plan first: 4-6 named colours with hex values, typefaces and their roles, a layout sketch (ASCII is fine) with alignment, and one or two principles that make this product different. Then check the plan: if it is what you would produce for any similar page, change that part. Spend boldness in one place; keep the rest quiet.

## Avoid the generated-UI look
Tells to avoid unless the brief asks for them: purple or indigo gradients, the same large radius and soft grey shadow on every card, identical card grids, an ALL-CAPS label above every heading, one word in a headline coloured or italicised, "01 / 02 / 03" markers on content that is not a sequence, a fade-and-slide on every section, lorem ipsum. Use the project's tokens, a spacing scale and real content.

## Components
- Reuse existing components and tokens first; never hard-code a colour or spacing value outside the scale.
- Small components that do one thing; compose them instead of adding many configuration props.
- Keep data fetching apart from presentation (a container loads data and handles loading, error and empty; the view only renders).
- Choose the simplest state that works: local state → lifted state → context (theme, auth, locale) → URL (filters, pages, anything shareable) → a server-cache library for remote data → a global store only for complex shared client state. Do not pass props through more than about 3 layers.
- Watch CSS specificity: class rules that cancel each other cause spacing bugs.

## States
Every view handles loading, empty, error, success and no permission. Empty screens invite the next action; errors say what happened and how to fix it. Forms validate inline, show server errors, and disable submit while sending.

## Interface copy
Name things in the user's words, not the system's ("notifications", not "webhook config"). Buttons say what happens ("Save changes", not "Submit"), and the same verb carries through ("Publish" → "Published"). Sentence case, active voice, no apologies or vague errors.

## Accessibility (WCAG 2.1 AA)
- Semantic elements (`button`, `nav`, `main`, `label`), not clickable `div`s; one `h1`, no skipped heading levels.
- Every input has a label; images have alt text (empty if decorative); icon buttons have an accessible name.
- Everything works with the keyboard, focus is visible, and dialogs move and trap focus; menus, tabs, dialogs and comboboxes follow the WAI-ARIA Authoring Practices patterns.
- Contrast 4.5:1 for text (3:1 for large text and control edges); colour is never the only signal.
- Respect `prefers-reduced-motion`; one deliberate motion moment beats animation everywhere.

## Feels native on phones
Test on a real phone; browser device emulation misses most of these.
- Hover styles only inside `@media (hover: hover) and (pointer: fine)`; give touch users `:active` press feedback (100-160 ms).
- Remove the tap flash (`-webkit-tap-highlight-color: transparent`) and add `touch-action: manipulation` to buttons and links.
- Full-height layouts use `100dvh` (app shells) or `100svh` (first screens), not `100vh`.
- Inputs at least 16px so iOS does not zoom; never disable zoom. Use `inputmode`, `type`, `autocomplete` and `enterkeyhint` for the right keyboard.
- `viewport-fit=cover` with `env(safe-area-inset-*)` padding for fixed headers, tab bars and sheets.
- `overscroll-behavior: none` on the page and `contain` on inner scroll areas; `user-select: none` on controls only, never on content.

## Performance
Images sized, lazy-loaded and in modern formats; no big library for a small job; long lists paginated or virtualised; space reserved for async content to avoid layout shift; line lengths under about 80 characters.

## Security
No secrets in front-end code or browser-exposed environment variables; never inject unsanitised HTML; tokens in httpOnly cookies where the backend supports it.

## Verify with what the project has
Run the project's own tests, type checks and linter; do not install a new framework just to check your work. Test validation rules and the main user flow, not implementation details.

*Ideas adapted from anthropics/skills frontend-design, addyosmani/agent-skills frontend-ui-engineering (MIT) and emilkowalski/skills mobile-native, rewritten for this library.*

## Checklist
- [ ] Design plan written and checked against generic defaults (when no design was given)
- [ ] Existing components and tokens reused; simplest state choice
- [ ] Loading, empty, error, success and no-permission states built
- [ ] Keyboard, labels, focus, contrast and reduced motion checked
- [ ] Hover, tap, viewport height, input zoom and safe areas right on a real phone
- [ ] Project's tests, type checks and linter pass
