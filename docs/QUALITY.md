# Evidence required for shipping

| Fixture | Exercise | Proof |
| --- | --- | --- |
| Minimal | Offline first launch, no credentials | Dependency graph, plugin registrant and native permissions contain no unselected providers |
| Puzzle | Daily rollover and corrupted saves | Same board after restore, last valid snapshot survives |
| Arcade | Pause, interruptions and replay | Same tick outcome at 60 and 120 Hz, no leaked timers |
| Commercial | Pending, refund, duplicate reward, no fill, airplane restart | No lost rights, duplicate grants or blocked play on ad failure |
| Purchases only | Cosmetics and restore | No ads SDK or ad identifiers |
| Portfolio | Malformed remote config and expired cache | Local fallback and no change to paid rights |
| Upgrade | Custom code, removed feature and failed migration | Diff, rollback and idempotent second run |

Add pairwise switch coverage and retain failed manifests as fixtures. Compare Android merged manifest and iOS linked frameworks, privacy declarations and entitlements after clean builds. Audit transitive licences, asset provenance and dependency notices. Record release download size, cold start, peak memory and frame p95 on named devices. At 60 Hz investigate frames over 16.7 ms and at 120 Hz over 8.3 ms. Review baseline changes explicitly.

Use fake providers in public CI. Run sandbox purchases, sign-in, consent and release rehearsals separately on real devices. Include RTL, 200% text, screen reader labels, reduced motion, high contrast, no audio and colour-independent feedback. Keep support bundles opt-in, previewable and redacted. Never include secrets, receipts or raw account IDs.
