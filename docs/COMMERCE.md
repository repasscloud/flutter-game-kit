# Monetisation engine

The default minimal game works offline. The optional portfolio policy uses an online free tier, one-time Ad-Free & Offline and Complete Edition. Each game can disable products, change the policy and map its own store identifiers. Show store-localised prices. AUD values below are design examples.

| Product | AUD | Grant |
| --- | ---: | --- |
| Free | 0 | Base game |
| Ad-Free & Offline | 3.99 | removeAds + offlinePlay |
| Premium themes | 1.99 | premiumThemes |
| Unlimited hints | 2.99 | unlimitedHints |
| Complete Edition | 6.99 | All four rights, plus configured premium levels |
| Hint packs of 10 / 50 / 100 | 0.99 / 2.99 / 4.99 | Consumable inventory |
| Additional level pack | 1.99 | Named non-consumable pack |
| Rewarded ad | 0 | Voluntary hint, retry or temporary cosmetic |

## Transaction rules

Subscribe to store updates before presenting the store. Persist transaction ID, product, platform, state and verification outcome. Pending and cancelled purchases confer no rights. Verify the product, app and transaction, grant once in a durable transaction, then finish or acknowledge. Retry incomplete work on startup. Track entitlement sources independently so refunding a bundle preserves individually owned items. Hide redundant offers. Disclose overlap before checkout. Never promise an automatic upgrade discount.

Store verified rights locally. No periodic expiry for permanent grants. Allow paid cold start offline indefinitely, including after a device reboot. Reconcile on reconnect. A timeout is unknown, never a revocation. Revoke only on authoritative evidence. Provide Restore Purchases on the offline gate and in settings. A reinstall or new device can require a connection. Avoid promising cross-store transfers or recovery of spent consumables.

For optional ASP.NET Core verification, define authenticated POST /v1/purchases/verify with store proof, game and transaction ID as idempotency scope. Return grant sources and revision. Validate provider notifications, deduplicate event IDs and ignore older revisions. Keep provider credentials server-side. Redact proofs and test delayed refunds. Document weaker fraud resistance in local-only mode.

## Connectivity and ads

For online-free games use a bounded reachability check at launch or between levels. A network interface alone is insufficient. Preserve progress and finish the current game on disconnect. Offer Retry, Restore and Upgrade with an explanation of connectivity. Keep locally generated challenges available to offline buyers. Queue scores until sign-in and connectivity return.

Disable banner and app-open placements by default. No forced ads during play or through level five. Require four completed levels between interstitials and a minimum 180 seconds since the last ad, including rewarded ads. If ineligible, consent is missing, load fails or inventory is empty, continue immediately. For removeAds suppress forced placements. Show voluntary rewards only when clearly disclosed. Complete Edition must have a direct path to standard rewards. Deduplicate earned callbacks by attempt ID. Never grant on close alone.

Test IDs only in samples. Ask the publisher for audience, markets and consent configuration before production. Block unconfigured production placements. Keep the privacy settings route available for withdrawal and review native disclosures per enabled SDK.
