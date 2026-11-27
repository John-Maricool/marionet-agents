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
- [ ] Dark mode designed, not inverted
- [ ] Theme switch needs no component changes
