# Alle 8 Repos — Statusmatrix der lokalen Revolution

Stand: 2026-12-12. Read-only geprüft, nur lokal; nichts gepusht, gelöscht oder archiviert. Kandidaten lagen erst in Quarantäne und wurden auf Secret-Muster, Token-Formen, E-Mails, URLs, lange Hex-Werte, Fallbegriffe und gefährliche Ausführung gescannt. Keine Werte übernommen oder ausgegeben. Ungeprüfte Monolithen, CSVs und HTML wurden nicht kopiert.

| Repo | Rolle | Übernommen | Nicht übernommen / Grund | Tests |
|---|---|---|---|---|
| Black-Six-Matrix | Hauptrepo | Policy-Engine, Registry-Loader, 5 neue Regeln | README mit maskiertem Schlüssel, Notebook-CSVs, HTML-Monolithen, leere Ordner, Backslash-CI | ja |
| aragon-backend- | Quelle, einziges Backend geplant | Phase 3: sauberer `backend_core.py` (Cache, Hash-Kette, AST-Ausdruck, Registry-Parser) | `main.py` Monolith mit api_key-Muster laut Audit; `render.yaml` mit Seal-Klartext und CORS `*`; `ingest-registry.py` enthält eingebettete Registry mit fallnahen Titeln und löscht eine vorhandene DB-Datei; Cache-Tests hängen an `main` und pytest | nein, nicht sicher isolierbar |
| Aragon-Ultima-Cockpit | Oberfläche / Prüfung | `b6_calm_validator.py` nach `sparten/03_pruefung/`, Zertifizierungszeile im Kopf entfernt | `app.py` Monolith mit token-Muster und Mocks; Pre-Commit-Hook ruft subprocess auf; Kernel-Loader an Streamlit/YAML-Konfiguration gebunden; CSV, Bilder, Duplikate | CALM ja |
| -b6-core-infrastructure | 06 Ausbau, Experiment | nichts | Go- und Rust-Server jeweils mit langem Hex-Identifikator und Netzwerk, Rust schreibt Dateien, Layout kaputt, keine Tests; Uptime-Monitor mit festen Netzwerkzielen | nein |
| Black-Six-Umtimate- | Archiv-Kandidat | nichts | README nur „New Generation“, HTML-Seite ungeprüft und nicht kopiert | nein |
| black-six-matrix_core | Archiv-Kandidat | nichts | README nennt ISO/TLA und eine Go-Datei, im Repo liegen laut Audit nur HTML und README; HTML nicht kopiert | nein |
| gdp-dashboard | getrennt, fremdes Template | nichts | Apache-2.0-Lizenz gelesen und respektiert, kein B6-Inhalt, Daten und App nicht übernommen | nein |
| B6-HYPERKERNEL-YGGDRASIL-OS | Idee / Archiv-Kandidat | nichts | nur README mit 6-Ring-, WORM-, eBPF- und AI-Act-Claims ohne Code oder Pipelines im Repo | nein |

## Teststand

Python 3.12.3, leere Umgebung, kein Bytecode: **30 Tests, alle OK** — 15 Policy-Engine, 5 Agenten-Registry, 4 CALM-Validator, 6 Backend-Kern. Die CI führt genau diese Unit-Tests aus.

## Ehrliche Grenze

„Alle 8 einbezogen“ heißt hier: jedes Repo hat eine begründete Rolle und einen Prüfstand. Es heißt nicht, dass Backend oder Cockpit schon laufen. FastAPI und Streamlit kommen erst nach Schlüsselrotation, Secret-Scan der Monolithen, Aufteilung und eigenen Tests ins Hauptrepo. Go/Rust bleiben Experiment. Archiv-Kandidaten sind nicht archiviert.
