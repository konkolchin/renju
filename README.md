# Renju

Japanese **five-in-a-row** (Renju rules) in the browser, with optional **Android** packaging and **robot** opponent (heuristic fallback or [Google Gemini](https://ai.google.dev/) when you supply an API key in the app).

## Play in the browser

Open [`index.html`](index.html) in a modern browser (or serve the folder with any static file server).

- **Humans:** two players on one device.
- **Robots:** pick your color; optional Gemini API key is stored locally in the browser/WebView (`localStorage`).

## Android app

The `android/` module is a thin **WebView** shell that loads the bundled game from assets. Opening the project in Android Studio builds a debug APK; release signing uses your own keystore (not included in this repo).

**Requirements:** JDK 17+ for Gradle (Android Studio usually configures this). If Gradle picks the wrong JDK, set `org.gradle.java.home` in `android/gradle.properties` locally — do not commit machine-specific paths.

From `android/`:

```bash
./gradlew assembleDebug
```

The Gradle task copies the root `index.html` into `app/src/main/assets/` before packaging.

## Console version

[`renju.py`](renju.py) is a small terminal implementation for quick local play/testing.

## License

Source is provided as-is for learning and personal use. Check Google Play listing policies and Gemini API terms if you publish a store build.