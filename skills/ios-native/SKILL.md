---
name: ios-native
description: Native iOS with Swift and SwiftUI — state management, Swift concurrency, Keychain storage, memory safety, permissions, background modes and App Store rules. Use when the project is a native iOS app (Xcode project, Swift Package, .swift files) or when a Flutter or React Native app needs iOS platform code.
---

# Native iOS (Swift, SwiftUI)

## Detect the stack first
- `.xcodeproj`, `.xcworkspace` or `Package.swift` with Swift sources: native iOS.
- Check the minimum iOS version and whether the UI is **SwiftUI** or **UIKit**. Follow what the project already uses.

## State in SwiftUI
- iOS 17+: `@Observable` models with `@State` for ownership and plain properties for passing down.
- Older targets: `ObservableObject` + `@Published`, owned with `@StateObject`, passed with `@ObservedObject` or `@EnvironmentObject`.
- Keep business logic in models or view models, not in `View` bodies.

## Look and feel (Human Interface Guidelines)
- System text styles (`.body`, `.headline`) so Dynamic Type works; test the largest sizes.
- Semantic colours (`.primary`, `.secondary`, asset catalog colours) so dark mode works; SF Symbols for icons, matched to the text weight.
- Standard containers before custom ones: `NavigationStack`, `TabView`, sheets, `List`; long lists use `List` or `LazyVStack`.
- Test with VoiceOver on, and on a real device.

## Swift concurrency
- Use `async/await`; update UI state on the main actor (`@MainActor` on view models).
- Start work with `.task {}` on views so it is cancelled when the view disappears; check `Task.isCancelled` in long work.
- Avoid unstructured `Task {}` that outlives its screen.

## Memory safety
- Closures stored by objects capture `[weak self]` to avoid retain cycles (timers, Combine sinks, delegates, network callbacks).
- Cancel Combine subscriptions and invalidate timers when the screen goes away.

## Secure storage
- Tokens and secrets go in the **Keychain** (directly or via a small wrapper), never in `UserDefaults`, plist files or logs.
- Choose an accessibility level such as `kSecAttrAccessibleAfterFirstUnlockThisDeviceOnly` for auth tokens.
- Secret API keys belong on the server, not in the app bundle.

## Networking
- `URLSession` with `async` APIs, timeouts, and retry for idempotent requests.
- App Transport Security stays on; no arbitrary loads in production.

## Permissions and background
- Every permission needs its `Info.plist` usage description (for example `NSLocationWhenInUseUsageDescription`); missing ones crash or get rejected.
- Background location needs "Always" authorization, the Location background mode, and a clear reason, or App Review rejects it.
- Push notifications: request permission in context, not on first launch.

## App Store rules that affect design
- Digital goods and subscriptions used inside the app generally must use In-App Purchase. Physical goods and real-world services (food, rides, deliveries) can use other payment providers such as Paystack, Flutterwave or Stripe.
- Apps that let users create accounts must let them delete their account in the app.
- A privacy manifest (`PrivacyInfo.xcprivacy`) is required when the app or its SDKs use certain APIs; keep third-party SDKs up to date.

## Testing
- Unit tests with XCTest or Swift Testing for view models and services, using protocol-based fakes.
- UI tests for the main flows; test on a small, older supported device.

## Review checklist
- [ ] No tokens in UserDefaults; Keychain used
- [ ] No retain cycles in stored closures; subscriptions cancelled
- [ ] UI updates on the main actor; tasks cancelled with the view
- [ ] Usage descriptions present for every permission
- [ ] Payment method allowed by App Store rules for this product type
- [ ] Dynamic Type, dark mode and VoiceOver checked
