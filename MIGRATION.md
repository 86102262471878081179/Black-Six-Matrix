# Migration: acht Repos, ein Hauptrepo

Grundlage: AUDIT_2026-12-12.md. Nichts löschen. Erst Schlüssel rotieren, dann übernehmen, testen, zuletzt Alt-Repos archivieren oder als Quelle markieren. Kein Code wird ungeprüft kopiert; dieses Staging enthält nur Texte.

## Zuordnung

| Alt-Repo | Ziel-Sparte | Was | Vorher klären |
|---|---|---|---|
| Black-Six-Matrix | Hauptrepo, 01 Kern / 03 Prüfung / 04 Archiv | Policy-Engine, Registry-Loader, Tests, Notebook-Index | GOOGLE_API_KEY in README widerrufen, 42 leere Ordner und Backslash-Namen bereinigen, CSVs scannen, CI-YAMLs prüfen |
| aragon-backend- | 01 Kern, 02 Dokumente, 06 Ausbau | FastAPI-main.py, Cache-Tests, Registry-Parser, Render-Konfiguration | api_key-Muster prüfen, CORS einschränken, falsche .db/.json reparieren, Monolith aufteilen, Tests ausbauen |
| Aragon-Ultima-Cockpit | 05 Oberfläche, 03 Prüfung | Streamlit-app.py, CALM-Validator, Pre-Commit-Hook, Kleinmodule | API_KEY-/token-Muster prüfen, Importe reparieren, Mocks markieren, Duplikate zur Matrix streichen, große Bilder und .csv prüfen |
| -b6-core-infrastructure | 01 Kern oder 06 Ausbau | Go-Server, Rust-Server, Uptime-Monitor | Backend-Entscheidung gegen FastAPI, Rust-Layout ordnen, kyber_seal ehrlich benennen, Tests schreiben |
| Black-Six-Umtimate- | 05 Oberfläche, Quelle | eine HTML-Seite | Inhalt lesen (Audit-Stopp durch Rate Limit), dann archivieren |
| black-six-matrix_core | 05 Oberfläche, Quelle | eine HTML-Seite | Inhalt lesen, dann archivieren |
| gdp-dashboard | bleibt getrennt | vermutlich Streamlit-Template mit eigener Lizenz | nicht als B6 ausgeben |
| B6-HYPERKERNEL-YGGDRASIL-OS | 06 Ausbau, Notiz | nur README | Sichtbarkeit klären, dann archivieren oder als Idee übernehmen |

## Reihenfolge

1. Sicherheit: alle Secret-Muster aus dem Audit prüfen, Echt-Schlüssel rotieren.
2. Repo-Auswahl für Muse freigeben, sonst bleibt alles lokales Staging.
3. README, PRIVACY, SECURITY, .gitignore und Sparten ins Hauptrepo.
4. Policy-Engine und Tests als ersten echten Kern übernehmen und lokal testen.
5. Backend-Entscheidung: FastAPI gegen Go/Rust. Verlierer bleibt Quelle.
6. Streamlit-Cockpit reparieren und als Oberfläche übernehmen.
7. CI nur für Code, dessen Tests lokal laufen. Aktuell ist keine CI in diesem Staging, weil kein Code übernommen und getestet wurde.
8. Alt-Repos archivieren, nicht löschen.

## Blocker

GitHub-Schreibzugriff ist blockiert, solange die Repos für Muse nicht ausgewählt sind. Dieses Paket ist deshalb nur lokal vorbereitet und nicht gepusht.

## Entscheidung 2026-12-12 (Thomas: „Entscheide du bitte“)

Python gewinnt. Hauptrepo Black-Six-Matrix, Policy-Engine als Kern, aragon-backend- FastAPI als einziges Backend, Aragon-Ultima-Cockpit Streamlit als Oberfläche. Go/Rust aus -b6-core-infrastructure nur Sparte 06 Ausbau/Experiment, kein zweites Backend. gdp-dashboard getrennt, HTML-Hüllen und Hyperkernel-README nach Sichtprüfung archivieren. Erst Secrets rotieren und Tests grün, dann CI und Push.
