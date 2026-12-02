# Renju

[![GitHub](https://img.shields.io/badge/GitHub-konkolchin%2Frenju-24292f?logo=github)](https://github.com/konkolchin/renju)
[![Topics](https://img.shields.io/badge/topics-renju%20·%20android%20·%20webview-4a90e2)](https://github.com/konkolchin/renju)

Japanese **five-in-a-row** ([Renju](https://en.wikipedia.org/wiki/Renju) rules) in the browser, packaged for **Android**, with a **robot** opponent (built-in heuristics or [Google Gemini](https://ai.google.dev/) when you add an API key).

![Renju board and warm UI](docs/screenshot.png)

## Features

| Mode | Description |
|------|-------------|
| **Humans** | Two players on one device (browser or phone). |
| **Robots** | Play Black or White vs Gemini; key stored in `localStorage`; offline fallback bot. |
| **Android** | Kotlin WebView app (`android/`), Play Store–ready AAB build flow. |
| **Console** | [`renju.py`](renju.py) for terminal play. |

Renju forbids certain Black patterns (overlines, double-threes, double-fours, etc.); the in-app **rules** panel summarizes controls and restrictions.

## Play in the browser

Open [`index.html`](index.html) locally, or use a static server:

```bash
python -m http.server 8765
# http://127.0.0.1:8765/index.html
```

## Android app

The `android/` module loads the bundled game from assets.

**Requirements:** JDK 17+ for Gradle. If needed, set `org.gradle.java.home` in `android/gradle.properties` on your machine (see commented example — do not commit personal paths).

```bash
cd android
./gradlew assembleDebug
```

Root `index.html` is copied into `app/src/main/assets/` during the build.

## Resume / portfolio

Public repo: **[github.com/konkolchin/renju](https://github.com/konkolchin/renju)** — also listed on the [profile README](https://github.com/konkolchin).

## License

Source is provided as-is for learning and personal use. Review [Google Play](https://play.google.com) policies and Gemini API terms before publishing a store build.