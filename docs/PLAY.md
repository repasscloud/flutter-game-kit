# Daily challenges, achievements and statistics

For a daily board use the UTC date, weekly use the Monday UTC date and monthly use YYYY-MM. Encode a versioned tuple such as ["hex-lock","daily","2026-12-31",1] as compact UTF-8 JSON. Specify a stable digest and deterministic fixed-width PRNG with test vectors before shipping. Avoid runtime hashCode or unspecified random sequences. Store seed, generator version, board and period at start. Midnight must never replace an active board.

Generate a solved Hex Lock path first, rotate tiles by multiples of 60 degrees and retain a solution witness. Reject solved starts. A witness bounds a solution but cannot certify optimal moves. Award optimal badges only with a proven minimum. Orbit Drop uses a fixed simulation step and records taps by tick. Use a fake clock and replay the same taps across display refresh rates.

Record completion once by session ID, including mode, period, duration excluding pauses, moves, score and hints. Partition bests by game, difficulty and scoring version. Compare fewer moves then faster time for puzzles and higher scores for arcade. Separate assisted runs. Use distinct consecutive UTC periods for streaks. Replaying a day cannot inflate a streak. Offline device clocks are suitable for casual play. Treat competitive submissions as untrusted.

| Award | Rule |
| --- | --- |
| First Steps / Getting Started / Dedicated / Master | 1 / 10 / 100 / 1000 completed levels |
| Perfectionist | Proven optimum |
| Independent | 20 unassisted clears |
| On Fire / Unstoppable | 7 / 30 daily streak |
| Speed Demon | Per-game time threshold |
| Collector | All standard cosmetics |

Register game-specific IDs such as hex_lock.perfect_rotation. Queue native unlocks per platform account and retry idempotently. Guests retain local stats. Never submit guest history to another account automatically. Share an opt-in localised result such as “Hex Lock · 31 Dec · 12 moves · 00:34 · 0 hints · 14-day streak” without spoilers, identifiers or tracking parameters.
