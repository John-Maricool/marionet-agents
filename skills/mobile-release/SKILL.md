---
name: mobile-release
description: Releasing Android and iOS apps — versioning, signing and key backup, store requirements (target API, privacy forms, account deletion), testing tracks, staged rollout and rollback. Use when preparing, automating or reviewing an app store release.
---

# Mobile release (Google Play and App Store)

Store requirements change every year. Check the current Google Play target API deadline (it moves each August) and Apple's current Xcode/SDK requirement before each release.

## Versioning
- Every upload needs a higher build number: Android `versionCode`, iOS `CFBundleVersion`. The user-facing version (`versionName` / `CFBundleShortVersionString`) follows semantic versioning.
- Flutter: `version: 1.4.0+42` in `pubspec.yaml` sets both. Tag the release in git.

## Signing
- **Android:** use Play App Signing; you keep the **upload key**. Back up the upload keystore and its passwords in a password manager or secret store, never in the repo. Losing it means a key reset request.
- **iOS:** certificates and provisioning profiles managed by Xcode automatic signing or a tool such as fastlane match; the App Store Connect API key lives in CI secrets.
- CI reads signing material from secrets; it is never committed.

## Store requirements checklist
- [ ] Android target SDK meets Google Play's current requirement
- [ ] iOS built with the currently required Xcode/SDK
- [ ] Google Play **Data safety** form and Apple **App Privacy** labels match what the app and its SDKs collect
- [ ] iOS privacy manifest present where required; third-party SDKs updated
- [ ] Account deletion available in the app (Apple) and via a web link (Google Play) if users can create accounts
- [ ] Permission explanations and any special declarations (background location, foreground service types) filled in
- [ ] Store listing, screenshots and contact details current
- [ ] Test account and notes provided for reviewers if login is required

## Release path
1. Build from a tagged commit in CI.
2. Upload to **internal testing** (Play) and **TestFlight** (iOS); smoke test sign-in, payments (test mode), and the main flows on real devices, including a low-end Android phone.
3. Move to closed or open testing if needed.
4. **Production with staged rollout** on Google Play (for example 10%, then 50%, then 100%) and phased release on the App Store.
5. Watch crash-free users and key errors before each increase.

Production submission needs human approval.

## Rollback
- Stores cannot roll back to an older build. Halt the staged rollout, then ship a fixed build with a higher build number.
- Keep risky features behind remote flags so they can be switched off without a release.

## Timing
- Review times vary from hours to days, and rejections add more. Never promise a client a same-day store release.

## Handover to clients
- The client owns the store accounts. Transfer or invite with the right roles, and document where signing keys are kept.
