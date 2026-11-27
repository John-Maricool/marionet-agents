---
name: visual-polish
description: What makes an interface look premium and trustworthy — visual hierarchy, spacing rhythm, typography, colour restraint, alignment, icons and imagery, with a polish-pass checklist. Use when designing screens, reviewing UI quality, or making an existing UI look better.
---

# Visual polish

## Hierarchy first
- Each screen has **one** primary thing to look at and **one** primary action. Make them obvious through size, weight and position, not colour alone.
- Use 2–3 levels of emphasis: primary, secondary, tertiary (muted). If everything is bold, nothing is.
- Group related items and separate groups with space before reaching for lines and boxes.

## Spacing rhythm
- Use a fixed scale (for example 4, 8, 12, 16, 24, 32, 48). Every gap comes from it.
- More space between groups than inside them. Generous outer padding (16–24 on phones) looks calmer and more expensive.
- Align everything to a few strong edges; misaligned items look cheap even when users can't say why.

## Typography
- One or two type families. Limit sizes to the type scale.
- Body text 14–16 on mobile, line height around 1.4–1.5; shorter, tighter lines for headings.
- Use weight and colour (secondary text colour) for hierarchy before adding more sizes.
- Numbers in tables and amounts: tabular figures so digits line up.

## Colour restraint
- Mostly neutrals; the brand accent marks the primary action and key highlights only.
- Status colours (red, green, amber) only for status, never decoration.
- Avoid pure black text on pure white for long reading; a very dark grey is softer.

## Details that signal quality
- Consistent corner radius and icon style (all outline or all filled, same stroke).
- Real content in designs: real-length names, prices in ₦, long product titles, empty and error states.
- Skeleton loaders shaped like the content instead of spinners for content areas.
- Touch feedback on every tappable element; disabled states clearly different.
- Images: consistent aspect ratios and cropping; no stretched logos.

## Polish pass (before handoff)
- [ ] One clear primary action per screen
- [ ] All spacing from the scale; edges aligned
- [ ] Text sizes from the type scale; no orphan words in headings where avoidable
- [ ] Accent colour used only for emphasis
- [ ] Icons one style and size family
- [ ] Empty, loading, error and long-content versions designed
- [ ] Checked on a small phone and in dark mode
