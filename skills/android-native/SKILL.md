---
name: android-native
description: Native Android with Kotlin and Jetpack Compose — architecture, coroutines and Flow, lifecycle, secure storage, background work, permissions and performance on low-end devices. Use when the project is a native Android app (Kotlin or Java, Gradle, AndroidManifest.xml) or when a Flutter or React Native app needs Android platform code.
---

# Native Android (Kotlin, Jetpack Compose)

## Detect the stack first
- `build.gradle(.kts)` with `com.android.application` and Kotlin sources: native Android.
- Check whether the UI is **Compose** (`@Composable`) or **Views/XML**, and the DI library (Hilt, Koin, none). Follow what the project already uses.

## Architecture
- Layers: UI (Composables) → ViewModel → repository → data sources (Retrofit/Ktor, Room, DataStore).
- UI state as one immutable `data class` exposed from the ViewModel as `StateFlow`; events go up as function calls.
- No business logic or network calls in Composables or Activities.

## Coroutines and Flow
- Launch work in `viewModelScope`; it is cancelled when the ViewModel is cleared.
- Do blocking I/O on `Dispatchers.IO` (Room and Retrofit suspend functions already handle this).
- Collect flows in the UI with `collectAsStateWithLifecycle()` (Compose) or `repeatOnLifecycle(Lifecycle.State.STARTED)` (Views), so collection stops when the screen is not visible. Plain `collectAsState()` keeps collecting in the background.
- Never use `GlobalScope`. Catch errors with `catch {}` on flows or `try/catch` around suspend calls, and show an error state.

## Secure storage
- Tokens and secrets: never in plain `SharedPreferences`, files, logs or the APK.
- Use the **Android Keystore** to hold keys, for example DataStore encrypted with Tink. `androidx.security:security-crypto` (EncryptedSharedPreferences) is deprecated; do not add it to new code.
- API keys that must stay secret belong on the server, not in `BuildConfig`.

## Background work and location
- Deferrable or guaranteed work: **WorkManager**. Ongoing user-visible work (live rider tracking): a **foreground service** with a notification and the correct `foregroundServiceType`.
- Background location needs `ACCESS_BACKGROUND_LOCATION`, a separate runtime request after foreground location, and a Google Play declaration explaining why. Ask only when the feature needs it.

## Permissions
- Request at the moment of use, explain why first, and handle "denied" and "don't ask again" with a path to Settings.
- Notifications need the `POST_NOTIFICATIONS` runtime permission on Android 13+.

## Performance on low-end devices
- Lists: `LazyColumn` with stable `key`s. Avoid heavy work in composition; use `remember`/`derivedStateOf`.
- Images: Coil with sizing and caching. Test on a low-RAM device and slow network.
- Enable R8 (minify and shrink) for release builds; keep ProGuard rules for reflection-based libraries.

## Networking
- Timeouts and retry with backoff; handle no-network as a normal state.
- TLS only; consider certificate pinning for payment and banking apps (with a rotation plan).

## Testing
- Unit test ViewModels with `kotlinx-coroutines-test` (`runTest`) and fake repositories.
- Compose UI tests for key flows; Room tests with an in-memory database.

## Review checklist
- [ ] Flows collected lifecycle-aware; no leaked jobs or listeners
- [ ] No secrets in SharedPreferences, logs or BuildConfig
- [ ] Every screen has loading, error, empty and offline states
- [ ] Permissions requested in context, denial handled
- [ ] Release build minified and tested
