# Delivery plan

Versions describe scope, with no imposed dates. Start #1, then #2, #3, #4 and #33. Build a thin playable fixture before expanding the service surface. Work on #19 and #20 as soon as #33 settles, so each later feature ships with a generator test. Use #25 and #26 as integration consumers throughout development. Finish #35 and #38 before #30, then #31. Platform expansion is separate.

## [0.1 · Workspace and public API](https://github.com/repasscloud/flutter-game-kit/milestone/1)

A minimal offline Flutter app boots with no vendor SDKs.

- [#1 Establish Dart workspace and package boundaries](https://github.com/repasscloud/flutter-game-kit/issues/1) — Resolve from a clean checkout and prove a minimal consumer has no ads, billing or Flame dependency.
- [#2 Define GameKit launch, configuration and lifecycle](https://github.com/repasscloud/flutter-game-kit/issues/2) — Exercise cold start, pause, resume, interruption, disposal and invalid configurations with fake services.
- [#3 Build workspace CI and contributor fixtures](https://github.com/repasscloud/flutter-game-kit/issues/3) — Demonstrate failures block broken exports and unformatted code without signing credentials.
- [#4 Implement versioned saves and preferences](https://github.com/repasscloud/flutter-game-kit/issues/4) — Test atomic writes, interrupted migration, corrupted data recovery and isolation across games.
- [#33 Implement a single feature resolver and versioned fgk.yaml](https://github.com/repasscloud/flutter-game-kit/issues/33) — Run identical fixtures in Dart and the planning prototype. Report a dependency chain for conflicts. Block #20 until resolver parity.

## [0.2 · Player experience](https://github.com/repasscloud/flutter-game-kit/milestone/2)

A localised, accessible shell runs on small iOS and Android screens.

- [#5 Ship overridable application shell](https://github.com/repasscloud/flutter-game-kit/issues/5) — Test back navigation, deep resume and feature flags hiding unavailable routes. Include branded placeholders.
- [#6 Create theme tokens and cosmetic inventory](https://github.com/repasscloud/flutter-game-kit/issues/6) — Golden test two distinct games and fall back safely when a cosmetic entitlement is revoked.
- [#7 Localise the kit and support accessible play](https://github.com/repasscloud/flutter-game-kit/issues/7) — Run pseudo-locale and RTL widget tests with 200% scaling and screen reader labels.
- [#8 Map game events to sound and haptics](https://github.com/repasscloud/flutter-game-kit/issues/8) — Pause on background, release audio resources and test with unsupported haptics and missing assets.

## [0.3 · Progression and replay](https://github.com/repasscloud/flutter-game-kit/milestone/3)

Daily play and progression survive offline restarts.

- [#9 Generate deterministic daily, weekly and monthly challenges](https://github.com/repasscloud/flutter-game-kit/issues/9) — Commit cross-platform vectors for leap day, year boundary, timezone changes and generator upgrades.
- [#10 Track milestones, streaks and statistics](https://github.com/repasscloud/flutter-game-kit/issues/10) — Replay duplicate events without double awards and test interrupted sessions and skipped days.
- [#11 Add Game Center and Google Play Games adapters](https://github.com/repasscloud/flutter-game-kit/issues/11) — Prove no scores leak between accounts and document sandbox checks on both platforms.
- [#12 Share results and invite ratings](https://github.com/repasscloud/flutter-game-kit/issues/12) — Snapshot moves, time, hints, streak and date. Handle cancelled sharing and unavailable rating APIs.
- [#36 Provide save recovery and deterministic replay diagnostics](https://github.com/repasscloud/flutter-game-kit/issues/36) — Inject a truncated save and a migration failure. Restore prior progress, exclude receipts and reproduce the original board.

## [0.4 · Purchases and offline access](https://github.com/repasscloud/flutter-game-kit/milestone/4)

Verified buyers can cold-start in airplane mode.

- [#13 Define products, grants and upgrade rules](https://github.com/repasscloud/flutter-game-kit/issues/13) — Table-test every SKU, duplicate purchases, bundle overlap, refunds and disabled products.
- [#14 Integrate direct Apple and Google billing](https://github.com/repasscloud/flutter-game-kit/issues/14) — Exercise pending, cancellation, duplicate delivery, crash between grant and completion, reinstall and restore on both sandboxes.
- [#15 Persist verified offline rights and connectivity policy](https://github.com/repasscloud/flutter-game-kit/issues/15) — Test airplane cold start months later, mid-level disconnect, captive portal, store timeout, reconnect and confirmed revocation.
- [#16 Specify optional verification and refund service](https://github.com/repasscloud/flutter-game-kit/issues/16) — Test stale, duplicate and out-of-order events. Keep the default kit usable without a RePass backend.
- [#17 Build consent-aware advertising and rewards](https://github.com/repasscloud/flutter-game-kit/issues/17) — Use fake clocks to cover no fill, consent denial, interruption, duplicate callbacks and every tier.
- [#18 Add privacy controls and optional analytics](https://github.com/repasscloud/flutter-game-kit/issues/18) — Prove no optional SDK initialises before permission and no purchase token, player identifier or raw receipt appears in diagnostics.

## [0.5 · FGK executable and templates](https://github.com/repasscloud/flutter-game-kit/milestone/5)

A fresh machine can generate a playable game without a source checkout.

- [#19 Package the fgk executable and command contract](https://github.com/repasscloud/flutter-game-kit/issues/19) — Activate locally and execute outside the repo. Compile a native binary and run without Dart installed.
- [#20 Generate puzzle, arcade and strategy projects](https://github.com/repasscloud/flutter-game-kit/issues/20) — Build each template in a path with spaces. Reject traversal, invalid IDs and existing destinations without data loss.
- [#21 Implement validate, assets, localisation, products and achievements](https://github.com/repasscloud/flutter-game-kit/issues/21) — Run valid and malformed fixtures in CI and verify deterministic regeneration with no secret output.
- [#22 Deliver safe upgrades and template compatibility](https://github.com/repasscloud/flutter-game-kit/issues/22) — Upgrade a modified old fixture twice and preserve custom gameplay, assets and release.yaml.
- [#23 Integrate FRK for generated app releases](https://github.com/repasscloud/flutter-game-kit/issues/23) — Run a fake-frk argument suite plus a pinned real Android rehearsal. Report unavailable iOS release support without claiming success.
- [#34 Add fgk configure for existing games](https://github.com/repasscloud/flutter-game-kit/issues/34) — Test adding achievements and removing ads while preserving modified sources, player data and existing buyer restore paths.
- [#38 Test feature combinations and native permission removal](https://github.com/repasscloud/flutter-game-kit/issues/38) — Record reproducible failing manifests and prove excluded providers are absent after both creation and upgrade.

## [0.6 · Portfolio and reference games](https://github.com/repasscloud/flutter-game-kit/milestone/6)

Two different game loops consume the same kit without forks.

- [#24 Publish a configurable More Games catalogue](https://github.com/repasscloud/flutter-game-kit/issues/24) — Test stale cache, offline launch, malformed feeds, invalid hosts and self-exclusion. Include example catalogue.
- [#25 Build Hex Lock puzzle reference](https://github.com/repasscloud/flutter-game-kit/issues/25) — Property-test generated solutions and verify progress survives kill, resume and offline completion.
- [#26 Build Orbit Drop arcade reference](https://github.com/repasscloud/flutter-game-kit/issues/26) — Replay fixed inputs at 60 and 120 Hz with equivalent outcomes and prove backgrounding freezes gameplay.
- [#27 Create interactive component showcase and game cookbook](https://github.com/repasscloud/flutter-game-kit/issues/27) — Run showcase without keys and map all portfolio concepts to reusable modules and unique game logic.
- [#37 Define resilient remote configuration and asset delivery](https://github.com/repasscloud/flutter-game-kit/issues/37) — Simulate corrupt payloads, offline first launch and service outages. Remote data cannot remove paid access, install code or enable unselected features.

## [1.0 · Public distribution and release assurance](https://github.com/repasscloud/flutter-game-kit/milestone/7)

Published packages and binaries pass clean-room consumer tests.

- [#28 Prepare pub.dev packages and API documentation](https://github.com/repasscloud/flutter-game-kit/issues/28) — Run publish dry-runs and inspect archives for secrets, path dependencies, private assets and broken examples.
- [#29 Build signed binaries and Homebrew distribution](https://github.com/repasscloud/flutter-game-kit/issues/29) — Smoke-test clean installs, version, create and uninstall. Stage formula in repasscloud/homebrew-tap dev with PR to main.
- [#30 Qualify generated apps and publish compatibility matrix](https://github.com/repasscloud/flutter-game-kit/issues/30) — Require Android and iOS evidence, release notes, migration guide and rollback rehearsal before stable tagging.
- [#31 Automate approved tag releases and post-install checks](https://github.com/repasscloud/flutter-game-kit/issues/31) — Rehearse without publishing. Verify fresh hosted install and binary generation after approval, never overwrite a published version.
- [#35 Audit generated app footprint and dependencies](https://github.com/repasscloud/flutter-game-kit/issues/35) — Fail on unexpected SDKs or permissions and measure device-specific regressions against reviewed baselines.

## [1.x · Optional platform expansion](https://github.com/repasscloud/flutter-game-kit/milestone/8)

Document feasibility before enabling additional targets.

- [#32 Evaluate web, macOS and Windows consumers](https://github.com/repasscloud/flutter-game-kit/issues/32) — Publish a tested capability matrix and propose separate implementation tickets for viable targets.
