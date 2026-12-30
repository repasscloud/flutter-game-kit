# Contributing

Branch from dev and open a focused PR into dev. Include a test that fails before a bug fix, update affected examples and document migration impact. Keep package APIs small and localise all player-facing strings. Review [the quality gates](docs/QUALITY.md).

Run python3 -m unittest discover -s tools and python3 tools/check.py. When working on Dart packages run flutter pub get at the root, dart format --output=none --set-exit-if-changed ., dart analyze and dart test or flutter test in each affected package with tests. Commit the workspace lockfile after verified resolution.

Maintainers can preview original issue metadata with python3 tools/triage.py using authenticated gh. The --apply flag adds missing labels and milestones in repasscloud/flutter-game-kit only. It preserves existing assignments. Do not use it to undo later deliberate triage decisions.
