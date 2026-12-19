---
name: visual-polish
description: What makes an interface look premium and trustworthy — visual hierarchy, spacing rhythm, typography, colour restraint, alignment, icons and imagery, with a polish-pass checklist. Use when designing screens, reviewing UI quality, or making an existing UI look better.
---

# Visual polish

## Hierarchy first
- Each screen has **one** primary thing to look at and **one** primary action. Make them obvious through size, weight and position, not colour alone.
- Use 2–3 levels of emphasis: primary, secondary, tertiary (muted). If everything is bold, nothing is.
- Emphasise values over labels: the amount "₦591,000" is big, the word "Balance" is small.
- Group related items and separate groups with space before reaching for lines and boxes.

## Spacing rhythm
- Use a fixed scale (for example 4, 8, 12, 16, 24, 32, 48). Every gap comes from it.
- More space between groups than inside them. Generous outer padding (16–24 on phones) looks calmer and more expensive.
- Align everything to a few strong edges; misaligned items look cheap even when users can't say why.

## Typography
- One or two type families. On one screen, about 4 text sizes and 2 weights are usually enough.
- Body text 14–16 on mobile, line height around 1.4–1.5; shorter, tighter lines for headings.
- Use weight and colour (secondary text colour) for hierarchy before adding more sizes.
- Numbers in tables and amounts: tabular figures so digits line up.

## Colour restraint
- Mostly neutrals; the brand accent marks the primary action and key highlights only. A rough guide: about 60% neutral background, 30% supporting colour (text, dark elements), 10% accent.
- Never use colour alone to carry meaning: add an icon or words (a red amount also gets a minus sign or "Failed").
- Status colours (red, green, amber) only for status, never decoration.
- Avoid pure black text on pure white for long reading; a very dark grey is softer.

## Avoid the "AI-generated" look
Generated UIs share tells that make a product look cheap and identical to others:
- Purple or indigo everything and big gradients, instead of the brand's own palette.
- Every corner maximally rounded, instead of a deliberate radius scale.
- The same generous padding everywhere, which flattens hierarchy.
- Uniform card grids where some items matter more than others.
- Heavy layered shadows; use few, soft shadows tinted to the background, or none if the design system is flat.
- Lorem ipsum or "John Doe" content that hides long names, big numbers and wrapping problems.

## Start from references, not from a template
When a screen needs a distinct look: study 2–3 good reference screens (from the client or well-made apps in the category), write down what works (hierarchy, density, navigation, states), then write a short design contract: the screen's job, its primary action, the states it needs, and patterns to avoid. Rebuild it in the product's own tokens and voice. Never copy another product's branding, icons, text or exact layout.

## Design the moments people remember
People remember the peak (the most emotional moment) and the end. Give the main success moment (payment sent, order placed, first goal hit) deliberate feedback, and end flows with a clear summary and next step. In money and health apps, calm and certain beats flashy.

## Details that signal quality
- Consistent corner radius and icon style (all outline or all filled, same stroke).
- Real content in designs: real-length names, prices in ₦, long product titles, empty and error states.
- Skeleton loaders shaped like the content instead of spinners for content areas.
- Touch feedback on every tappable element; disabled states clearly different.
- Images: consistent aspect ratios and cropping; no stretched logos.

*Some ideas adapted from addyosmani/agent-skills frontend-ui-engineering (MIT) and ceorkm/mobile-app-ui-design, rewritten for this library.*

## Polish pass (before handoff)
- [ ] One clear primary action per screen
- [ ] All spacing from the scale; edges aligned
- [ ] Text sizes from the type scale; no orphan words in headings where avoidable
- [ ] Accent colour used only for emphasis; colour never the only signal
- [ ] No "AI look" tells (generic purple gradients, uniform cards, heavy shadows, placeholder text)
- [ ] The success moment and the end of the flow are designed
- [ ] Icons one style and size family
- [ ] Empty, loading, error and long-content versions designed
- [ ] Checked on a small phone and in dark mode
