---
name: motion-design
description: Purposeful UI motion and micro-interactions — when to animate, durations and easing, transitions, loading and feedback animations, Lottie and Rive assets, and reduced-motion support. Use when designing or building animations, transitions or animated graphics.
---

# Motion design

## Motion has a job
Animate only to: show cause and effect (tap → result), guide attention, show where something came from or went, or make waiting feel shorter. Decoration that slows the user down gets removed.

## Timing
- Small UI changes (button press, toggle, fade): about 100–200 ms.
- Medium (cards expanding, sheets, page transitions): about 200–350 ms.
- Large or full-screen: up to about 400–500 ms. Longer feels slow.
- Exits are slightly faster than entrances.

## Easing
- Entering: decelerate (ease-out). Exiting: accelerate (ease-in). Moving on screen: standard ease-in-out.
- Avoid linear motion for UI, except progress indicators and continuous loops.
- Springs suit drags and gestures; keep them lightly damped, without long bouncing.

## Patterns
- **Shared element / container transform:** a card expands into its detail page so users keep their place.
- **Staggered lists:** short stagger (around 20–40 ms per item, capped) on first load only, not on every scroll.
- **Feedback:** pressed state, success check, shake on wrong PIN, pull-to-refresh progress.
- **Loading:** skeleton shimmer, subtle and slow; never block input with a long intro animation.

## Assets
- **Lottie** for illustrative animations exported from After Effects; **Rive** for interactive, state-driven animations. Keep files small and test on low-end devices.
- Social and marketing animations: hook in the first second, readable text on a phone, captions for sound-off viewing.

## Accessibility
- Respect reduced motion: `prefers-reduced-motion` (web), Reduce Motion (iOS), "Remove animations" (Android); in Flutter check `MediaQuery.disableAnimations`. Replace movement with fades or instant changes.
- Nothing flashes more than three times per second.

## Specification for developers
For each animation give: trigger, properties that change, start and end values, duration, easing, and the reduced-motion alternative.
