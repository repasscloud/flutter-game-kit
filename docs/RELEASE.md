# Release runbook

## FGK distribution

1. Verify package names, publisher ownership and tested SDK floors. The scaffold starts at Dart 3.6 as a provisional workspace floor. Keep root private. Each candidate needs its own MIT licence, documented exports, repository metadata, changelog, examples, tests and archive exclusions.
2. Resolve the workspace, run the quality matrix and remove publish_to none only for reviewed candidates. Use hosted version constraints. Run flutter pub publish --dry-run for Flutter packages and dart pub publish --dry-run for Dart packages. Inspect contents. Publish dependencies before consumers, rechecking dry runs as versions become available.
3. In tools/game_cli declare executables mapping fgk to fgk and implement bin/fgk.dart. Embed templates and registry. Test dart pub global activate --source path . and dart compile exe bin/fgk.dart -o fgk outside the source tree. The executable can print help without Dart. Generating Flutter projects requires Flutter.
4. After reviewed dev → main promotion, gate version tags and publishing behind protected GitHub Actions environments. Build on matching macOS arm64/x64, Linux arm64/x64 and Windows x64 runners. Sign and notarise macOS, produce SHA-256 checksums, verification instructions and provenance. Smoke-test extracted archives, PATH, version, create and uninstall. Test hosted dart pub global activate flutter_game_kit_cli and flutter pub add rpc_game_kit in a clean consumer.
5. Stage a checksummed fgk formula in repasscloud/homebrew-tap on dev with PR to main. Verify fresh install, upgrade and removal. Record Flutter, Dart, OS, FRK and template versions. On partial failure resume only missing outputs, preserve immutable releases and issue a patch for broken versions.

## Generated Flutter apps

Use [FRK](https://github.com/repasscloud/flutter-release-kit) for generated app releases. Pin and record the tested version. Respect FVM. Delegate through an argument array in the app directory, inherit interactive prompts, forward cancellation and return the child exit code. FGK must never own signing keys, release tags or a second version bump.

```sh
frk --help
frk init
frk init --gradle
frk keys init android
frk doctor
frk release v1.0.0 android --dry-run
```

Run init only when release.yaml is absent. Review the printed Gradle snippet and apply once. Key creation is an explicit publisher action. Keep dist ignored. Check a clean worktree, tool support and test credentials before rehearsal. For an approved real release use the same command without --dry-run, then frk verify. If interrupted inspect state before frk release --abort. Never auto-retry a real release. The inspected FRK README lists iOS build support and [pending iOS release support](https://github.com/repasscloud/flutter-release-kit/issues/11). Probe the installed version and explain any unsupported target. Never report a build as a store release.
