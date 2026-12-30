# Flutter Game Kit (FGK)

Build small Flutter games from a common set of selectable features. Choose a puzzle, arcade or strategy template, preview the dependencies, then customise the game in its own repository. [Flutter Release Kit](https://github.com/repasscloud/flutter-release-kit) handles app releases.

**Status • Planning and workspace scaffold.** The Python preview works today. The Dart APIs, fgk binary, playable templates and pub.dev releases are planned. Start with [the roadmap](docs/ROADMAP.md) or [Claude's implementation guide](CLAUDE.md).

## Try the feature planner

Requires Python 3.10+ with no external packages. It prints a plan without writing files.

```sh
python3 tools/preview.py --preset offline --with hints,undo --without audio
python3 tools/preview.py --preset minimal --with purchases
python3 -m unittest discover -s tools
```

## Planned developer experience

```sh
dart pub global activate flutter_game_kit_cli
fgk create hex-lock --template puzzle --org com.repasscloud
# Or add the Flutter runtime to an existing app
flutter pub add rpc_game_kit
```

The wizard offers individual checkboxes, including a minimal option. A developer can choose local achievements without signing players in, sell cosmetics without ads, or ship a fully offline game. The project includes only selected integrations and their disclosed requirements.

## Design guides

| Area | What to read |
| --- | --- |
| Shared functionality | [Package responsibilities and screen contracts](docs/ARCHITECTURE.md) |
| Game configuration | [Picker, CLI, manifest and upgrades](docs/CREATION.md) |
| Monetisation engine | [Purchases, rewards and offline policy](docs/COMMERCE.md) |
| Daily challenges, achievements and statistics | [Progression and replay](docs/PLAY.md) |
| Cross-promotion | [Catalogue, hosting and 20 game ideas](docs/PORTFOLIO.md) |
| Distribution | [pub.dev, binary, Homebrew and FRK](docs/RELEASE.md) |
| Testing | [Quality gates and recovery](docs/QUALITY.md) |

## Technology stack

| Component | Technology |
| --- | --- |
| Framework | Flutter / Dart |
| Simple game rendering | CustomPainter |
| Advanced game rendering | Flame, optional |
| Animations | Flutter animation APIs |
| Local storage | SQLite / Drift |
| Preferences | SharedPreferences |
| Audio | audioplayers |
| Advertising | Google Mobile Ads |
| Purchases | in_app_purchase |
| Localisation | Flutter ARB |
| Gaming services | Game Center / Play Games |
| Remote configuration | Cloudflare Workers |
| Static assets | Cloudflare R2 |
| Optional verification API | ASP.NET Core |
| CI/CD | GitHub Actions |
| Releases | Flutter Release Kit |

iOS and Android first. The public kit ships without RePass service credentials, mandatory endpoints or advertising IDs. See [contributing](CONTRIBUTING.md), [security](SECURITY.md) and the [MIT licence](LICENSE).
