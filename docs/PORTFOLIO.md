# Portfolio and cross-promotion

Generate games into independent repositories with distinct art, rules and store identities. Use the showcase for keyless demos. Start with Hex Lock and Orbit Drop to test turn-based and real-time loops before adding more adapters.

| Template | Game concepts and distinct mechanics |
| --- | --- |
| Puzzle | Hex Lock rotates circuits. Colour Collapse clears groups. One Line traces edges once. Grid Shift moves rows. Lights Out toggles neighbours. Mirror Mind redirects beams. Number Forge combines operands. Tile Escape slides blockers. |
| Arcade | Orbit Drop transfers between orbits. Stack Perfect trims overhangs. Gravity Flip reverses gravity. Pulse times ring alignment. Split Second controls two objects. Safe Cracker stops a dial. Colour Rush matches barriers. |
| Strategy and memory | Blink reproduces patterns. Minefield recalls hazards. Territory expands connected regions. Sequence repeats cues. Last Light spends limited flashes in a maze. |

For Mirror Mind, trace each beam through discrete cell and direction states and stop at a repeated state. For Last Light, seed a connected maze and preserve the flash budget across restarts. Give both non-colour cues and a reduced-motion mode.

## More Games

Ship a bundled fallback. Optionally serve versioned JSON through a Worker and icons/screenshots from R2. Let publishers supply their own HTTPS endpoints. Never hardwire a RePass endpoint in third-party games.

```json
{"schema":1,"games":[{"id":"hex-lock","names":{"en":"Hex Lock"},"category":"puzzle","featured":true,"icon":"https://example.org/hex.webp","screenshots":[],"platforms":{"ios":null,"android":null}}]}
```

Hide the example until a verified native store URL exists. Filter current game, unpublished titles, region and platform before sorting featured and recent releases. Fall back from exact locale to language to default. Allow only publisher-approved asset hosts and official store links. Bound bytes and time, use ETags, validate digests and cache the last valid feed. Unknown schemas fall back locally. Do not fetch executable content or let remote config change purchases, consent or required connectivity. Keep promotions user-initiated and never interrupt play.
