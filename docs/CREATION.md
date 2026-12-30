# Create and configure games

Planned CLI contract. The runnable [Python preview](../tools/preview.py) exercises feature resolution only.

1. Ask for game title, slug, organisation, destination, iOS and/or Android, then puzzle, arcade or strategy. Convert hex-lock to Dart package hex_lock and validate native identifiers separately.
2. Choose minimal, offline, portfolio or replay a saved manifest. Show grouped checkboxes, Space to toggle, select none, keyboard navigation, dependency details and a final review. Template choice never locks commercial choices.
3. Show inferred dependencies, native permissions, missing credentials, online behaviour, server requirements and proposed files. Allow back, cancel and dry-run before any writes.
4. Generate in a temporary sibling directory, validate, then move atomically. Never overwrite a destination, follow a symlink outside it or invoke a shell with user input. Write tests, branding placeholders, ARB, dependency pins, generated registrations and FRK guidance.

## Feature catalogue

| Group | Independent switches |
| --- | --- |
| presentation | shell, themes, haptics, audio, flame, accessibility |
| play | saves, preferences, hints, undo, statistics, achievements, daily, weekly, monthly, streaks, share, ratings |
| platform | game-center, play-games, leaderboards |
| commercial | ads, rewarded, interstitials, purchases, offline-upgrade, cosmetics, unlimited-hints, complete-edition, level-packs, verification |
| portfolio | promotion, remote-config, assets, analytics |

The [registry](../tools/features.json) defines presets and dependencies. Exclude preset defaults first, merge explicit additions, then compute the transitive closure. Reject unknowns, cycles and blocked dependencies with the full chain. Daily implies saves. Rewarded implies ads. Purchases alone imply neither ads nor connectivity gating. The offline preset is a local starting point. The paid offline upgrade belongs to the commercial policy.

Game Center and Play Games apply to their respective platforms. Allow local scores without either. Validate platform mismatches before writing. Keep ARB scaffolding, baseline accessibility and lifecycle safety in every project. The accessibility option adds in-game controls. Keep analytics off unless expressly selected and consented to.

## Planned commands

```sh
fgk create hex-lock --name "Hex Lock" --org com.repasscloud --platforms ios,android \
  --template puzzle --preset offline --with hints,undo --without audio --non-interactive --dry-run
fgk create orbit-drop --template arcade --preset minimal --with haptics,statistics
fgk create my-game --config fgk.yaml --non-interactive
fgk configure --with achievements --without audio --dry-run
fgk upgrade --dry-run
```

Non-interactive mode requires all identity values from arguments or manifest. Return 0 on success, 2 for configuration, 3 for missing tools and 1 for execution failure. Support --json on diagnostics. Expose doctor, validate, assets, localisation, products and achievements commands. Never print secrets.

## Example fgk.yaml

```yaml
schema: 1
id: hex-lock
name: Hex Lock
org: com.repasscloud
platforms: [ios, android]
template: puzzle
preset: minimal
with: [shell, themes, daily, hints, undo, statistics]
without: [ads, purchases, analytics]
access: offline
```

Save requested choices and exclusions in fgk.yaml. Pin template version, generator version, resolved graph and managed file hashes in fgk.lock. Regenerating from both must produce the same tree. Keep hand-written gameplay separate. Show diffs, back up changed files, reject conflicts and restore on failure. Removing providers must remove native registrations and declarations while protecting existing purchases and player data. Require a migration plan before removing a paid product's restore path.
