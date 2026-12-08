---
name: ui-theming
description: Building themeable UIs with design tokens — token layers, light and dark mode, Material 3 and iOS conventions, white-label client themes, and mapping tokens to Flutter ThemeData and web CSS variables. Use when creating or changing a theme, colour system, dark mode or brand skin.
---

# UI theming

## Three token layers
1. **Primitive** (raw values): `orange-500: #F26B1D`, `gray-900: #111111`, `space-4: 16`.
2. **Semantic** (meaning): `color.bg.surface`, `color.text.primary`, `color.action.primary`, `color.status.error`, `radius.card`.
3. **Component** (only when needed): `button.primary.bg`, `input.border.focus`.

Components use semantic tokens only. A new theme (dark mode, a client's brand) changes the mapping from semantic to primitive, never the components.

## Colour system
- Roles, not paint: background, surface, surface-raised, text primary/secondary/disabled, border, action primary/secondary, and status (success, warning, error, info), each with an "on" colour for text on top.
- One accent colour used with restraint for the primary action and key highlights; everything else neutral.
- Check contrast for every text/background pair: 4.5:1 for body text, 3:1 for large text and for UI parts like borders and icons.

## Contrast: calculate, never guess
WCAG contrast = (L1 + 0.05) / (L2 + 0.05), where L1 is the relative luminance of the lighter colour and L2 of the darker. Body text needs at least **4.5:1**; large text and UI parts (borders, icons) at least **3:1**. If you cannot calculate a pair, write "contrast not calculated" and ask for a check with a contrast tool. Never state that a pair passes without its number.

Reference ratios (calculated):

| Colour | on white #FFFFFF | on dark #121212 | on black #000000 |
| --- | --- | --- | --- |
| #BBBBBB light grey | 1.92 ✗ | 9.76 | 10.94 |
| #999999 grey | 2.85 ✗ | 6.58 | 7.37 |
| #767676 grey | 4.54 ✓ (lightest grey that passes on white) | 4.12 ✗ | 4.62 |
| #595959 dark grey | 7.00 | 2.67 ✗ | 3.00 ✗ |
| #333333 near-black | 12.63 | 1.48 ✗ | 1.66 ✗ |
| #F97316 bright orange | 2.80 ✗ | 6.68 | 7.49 |
| #EA580C orange | 3.56 (large text only) | 5.26 | 5.90 |
| #C2410C dark orange | 5.18 | 3.62 (large text only) | 4.06 ✗ |

Bright orange brands: use orange for buttons with **black** text, for icons, or as text on dark backgrounds; use a darker orange (around #C2410C) for small orange text on white.

## Dark mode
- Not an inverted light theme. Use dark grey surfaces (Material suggests around #121212) with lighter surfaces for raised layers; pure black only for OLED-focused designs.
- Desaturate and lighten accents so they don't vibrate on dark backgrounds; re-check every contrast pair.
- Shadows barely show in dark mode: show elevation with lighter surfaces instead.
- Follow the system setting by default, with an in-app override.

## Platform conventions
- **Android / Material 3:** colour roles from a seed colour (`ColorScheme.fromSeed`), tonal surfaces, optional dynamic colour from the wallpaper on Android 12+; keep brand colour for key actions if dynamic colour is used.
- **iOS / HIG:** semantic system colours (`label`, `systemBackground`), Dynamic Type for text sizes, SF Symbols weights matching text.
- Cross-platform apps share tokens but may adapt components (switches, sheets, navigation) to each platform.

## Typography and shape tokens
- A type scale of about 6–8 named styles (display, title, headline, body, label, caption) with size, weight and line height; support the user's text-size setting.
- Radius, spacing (4 or 8 point steps), elevation and icon sizes are tokens too.

## White-label and client brands
- Expose a small set of brand inputs (primary colour, secondary, logo, font) and derive the rest; validate contrast automatically when a client picks colours.
- Never hard-code a client's colours in components.

## In code
- **Flutter:** `ThemeData` with `ColorScheme` and `TextTheme` for standard roles; `ThemeExtension` for custom tokens (status colours, spacing); read via `Theme.of(context)`. No hex values in widgets.
- **Web:** CSS custom properties (`--color-bg-surface`), switched with `prefers-color-scheme` and a `data-theme` attribute.
- **React Native:** a theme object from a provider; no inline hex values.

## Review checklist
- [ ] No hard-coded colours or sizes in components
- [ ] Every text/background pair passes contrast in light and dark
- [ ] Any colour the request names is checked against the contrast table (or calculated); if it fails, say so with the ratio and give a passing alternative
- [ ] Dark mode designed, not inverted
- [ ] Theme switch needs no component changes
