---
name: react-native
description: React Native and Expo with TypeScript — project structure, state and data fetching, secure storage, lists and performance, native modules, and over-the-air update rules. Use when the project is React Native (react-native or expo in package.json).
---

# React Native (TypeScript, Expo)

## Detect the stack first
- `package.json` with `react-native` or `expo`: React Native. Check for Expo (`app.json`/`app.config` with `expo`) versus a bare project, and the navigation library (Expo Router or React Navigation).
- Follow the project's existing state library (React Query, Redux Toolkit, Zustand) instead of adding another.

## Structure
- TypeScript everywhere, strict mode.
- Screens stay thin; data access in hooks or services; shared UI in components.
- Server state with a fetching library (for example React Query) for caching, retries and loading states; local UI state with hooks.

## Secure storage
- Tokens and secrets: `expo-secure-store` or `react-native-keychain` (iOS Keychain, Android Keystore).
- Never in `AsyncStorage`, MMKV without encryption, logs, or the JS bundle. Anything in the bundle, including `.env` values compiled in, is public.

## Lists and performance
- Long lists: `FlatList` (or FlashList) with `keyExtractor`, never `ScrollView` with `.map()` over large data.
- Memoise list items (`React.memo`) and callbacks passed to them; avoid creating heavy objects in render.
- Images sized and cached; test release builds on a low-end Android device, not just a simulator.

## Effects and subscriptions
- Every `useEffect` that subscribes (sockets, location, event listeners, timers) returns a cleanup function.
- Guard state updates after unmount when awaiting async work (abort controllers or cancellation flags).

## Native code
- Prefer maintained libraries with New Architecture support. Write a native module only when no maintained option exists, and keep it small.
- With Expo, use config plugins instead of editing native folders by hand.

## Over-the-air updates
- OTA (for example EAS Update) can ship JS and asset fixes only. Native changes need a store release.
- Store rules forbid using OTA to change the app's main purpose or add features that bypass review.

## Testing
- Jest + React Native Testing Library for components and hooks; mock network at the boundary.
- End-to-end with Detox or Maestro for the main flows.

## Review checklist
- [ ] No tokens in AsyncStorage; secure storage used
- [ ] No secrets in the JS bundle or env files shipped to the app
- [ ] FlatList for long lists; items memoised
- [ ] Every subscription cleaned up
- [ ] Loading, error, empty and offline states on each screen
