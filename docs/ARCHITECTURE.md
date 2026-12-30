# Runtime boundaries

The root is a private Dart workspace. The 16 directories below are the initial package map. The Dart CLI lives in [tools/game_cli](../tools/game_cli). Each generated game owns its art, rules, signing, store listings, saves and release history.

| Package | Contract |
| --- | --- |
| [rpc_game_core](../packages/rpc_game_core) | Pure Dart game lifecycle, configuration, clock, RNG and service interfaces. Test determinism with fake time. |
| [rpc_game_ui](../packages/rpc_game_ui) | Overridable Flutter routes and reusable controls. Test keyboard, focus and small screens. |
| [rpc_game_audio](../packages/rpc_game_audio) | Map feedback events to audioplayers. Test mute and background interruption. |
| [rpc_game_haptics](../packages/rpc_game_haptics) | Map feedback to supported vibration patterns. Respect preferences and no-op safely. |
| [rpc_game_themes](../packages/rpc_game_themes) | Theme tokens, contrast palettes and cosmetic previews. Test entitlement fallback. |
| [rpc_game_storage](../packages/rpc_game_storage) | Drift saves, migrations and restoration. Keep preferences separable from the database adapter. |
| [rpc_game_achievements](../packages/rpc_game_achievements) | Local event rules, statistics and idempotent awards. Test duplicate events. |
| [rpc_game_challenges](../packages/rpc_game_challenges) | Versioned challenge generators and streaks. Pin UTC test vectors. |
| [rpc_game_leaderboards](../packages/rpc_game_leaderboards) | Abstract leaderboard ports and offline queue. Isolate native providers by platform and account. |
| [rpc_game_ads](../packages/rpc_game_ads) | Consent-aware Google Mobile Ads integration. Test callbacks with fakes and never require ad fill. |
| [rpc_game_purchases](../packages/rpc_game_purchases) | Direct in_app_purchase provider and transaction completion. Exercise retries and refunds. |
| [rpc_game_entitlements](../packages/rpc_game_entitlements) | Pure Dart verified grants and policy decisions. Test overlapping purchases without store dependencies. |
| [rpc_game_localisation](../packages/rpc_game_localisation) | Flutter ARB translations, delegates and overrides. Test RTL and plural rules. |
| [rpc_game_analytics](../packages/rpc_game_analytics) | Opt-in telemetry port, redaction and consent withdrawal. Default to no collection. |
| [rpc_game_promotion](../packages/rpc_game_promotion) | Portfolio catalogue, filtering and cached cards. Test corrupt feeds offline. |
| [rpc_game_kit](../packages/rpc_game_kit) | Flutter entry point for GameKit.launch and service registration. Never import every optional SDK. |

## Composition

Keep core free of Flutter, database and vendor dependencies. The kit depends on core and Flutter. Optional implementations depend inward. Generated code registers selected adapters through typed ports. Separate provider packages where needed to keep native dependencies out of unselected builds. Avoid barrel exports of optional plugins. Keep the Python preview out of the production toolchain.

Proposed application boundary once implemented

```dart
Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await GameKit.launch(GameConfig(
    id: 'hex-lock',
    gameplay: HexLockGame(),
    theme: HexLockTheme(),
    services: generatedServices(),
  ));
}
```

Validate capabilities before boot, restore preferences and local grants, then mount UI. Defer network calls until consent and an active session. Pause time, audio and input together on interruption. Save atomically on safe transitions and dispose subscriptions on exit. Missing optional providers return an unavailable state with a local alternative.

## Shared functionality

Provide overridable splash, main menu, continue, levels, tutorial, settings, pause, results, game over, stats, awards, rankings, store, restore, cosmetics, privacy, portfolio, rating and sharing. Hide routes when their capability is absent. Every visible string uses ARB including plural forms. Respect system accessibility settings even in minimal projects.

Support light, dark, system, AMOLED, high contrast, non-colour cues, colour-blind palettes, typography overrides, reduced motion and cosmetic previews. Map tap, select, invalid move, countdown, success, failure, level complete, achievement, purchase, high score and game over to independently mutable audio and haptics. Game rules run independently of feedback callbacks.

Use versioned Drift tables keyed by game, profile and slot for snapshots, grants, inventory, events and submission queues. Store volume and presentation preferences separately. Preserve the last valid snapshot before migration. Treat unavailable storage as a visible error and avoid overwriting the last save.
