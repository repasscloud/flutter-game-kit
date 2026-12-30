# Claude implementation brief

Read README.md, docs/ROADMAP.md, docs/CREATION.md and the selected issue. Start at #1 on a new branch from current dev. The workspace is a scaffold. Run the Python checks first. Resolve Flutter dependencies and record actual SDK versions before committing a lockfile. Implement #2 and #33 early to prove one minimal, playable game and a shared feature resolver. Use #3 for CI and #4 for storage. Continue in dependency order, leaving blocked platform tests explicitly pending.

- Keep packages and tools/game_cli in the specified locations. Generate the registry into the pure Dart executable. Python is a planning oracle only. No optional vendor imports in core or the default runtime.
- Each feature requires picker metadata, dependency rules, diagnostics, disabled-state tests, ARB, example usage and upgrade behaviour. Never silently enable tracking or commercial features. See docs/COMMERCE.md.
- Work one reviewable change at a time. Reference issue numbers, tests, migration impact and remaining blockers. Run format, analysis, unit/widget tests and applicable generated-app tests. Do not mark unrun checks green.
- Open PRs into dev. Request @codex review on each PR, address actionable findings, rerun checks and request another review after fixes. Merge only when authorised, green and clear of outstanding review. If review is unavailable record it and continue independent work. Never self-promote dev to main, publish, tag, deploy or create production credentials during implementation.
- Use FRK for generated games. Follow docs/RELEASE.md. Keep test keys and real store data out of the repository. Preserve user modifications and existing entitlements.
- Report completed issue numbers, commit IDs, checks, blockers and the next ready issue. Update the roadmap when scope changes.

## Starting prompt

> Read CLAUDE.md and the linked roadmap. Implement FGK from #1 onwards on feature branches from dev. Deliver small tested PRs into dev, follow the Codex review loop, and continue independent tasks if credentials or hardware are missing. Keep all releases and main branch promotion pending.
