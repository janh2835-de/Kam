# KAMINWÄCHTER – Android-Projekt

Dieses Projekt verpackt das lokal gespeicherte Kaminwächter-Spiel in eine Android-App.
Die Spielinhalte liegen in `app/src/main/assets/www/` und funktionieren ohne Internet.
Die App benötigt keine Berechtigungen und fordert keine Netzwerkverbindung an.

## APK automatisch bauen (ohne Android Studio auf deinem PC)

1. Lade dieses Repository auf GitHub hoch und committe es auf `main`.
2. Öffne im Repository den Reiter **Actions**.
3. Wähle **Build Kaminwaechter APK** und starte **Run workflow** (oder warte nach dem Push).
4. Öffne den abgeschlossenen Workflow-Lauf. Unter **Artifacts** findest du `Kaminwaechter-Android-APK`.
5. Lade das Artifact herunter, entpacke es und installiere `app-debug.apk` auf deinem Xiaomi.
   Falls Android fragt, erlaube Chrome/Dateimanager die Installation unbekannter Apps.

## JVM-Tests

Die Android-Wrapper-Tests laufen mit `gradle testDebugUnitTest`.

## Technische Daten
- App-Name: Kaminwächter
- Paket-ID: `com.kaminwaechter.simulator.debug` (Debug-Build)
- Mindestversion: Android 6.0 (API 23)
- Zielversion: Android 14 (API 34)
- Hochformat, lokale WebView, offline spielbar
- Keine Internet-, Standort- oder sonstigen Laufzeitberechtigungen

## Hinweis
Eine APK-Datei wird hier nicht vorgetäuscht: Diese Umgebung hat keinen Android SDK/Gradle-Installationssatz und keinen ausgehenden Netzwerkzugriff, um ihn nachzuladen.
Das Projekt enthält stattdessen einen GitHub-Actions-Build, der die APK auf einem Android-Buildrunner erzeugt.
Der Debug-Build ist zum direkten Testen auf deinen eigenen Geräten gedacht, nicht als Play-Store-Release.
