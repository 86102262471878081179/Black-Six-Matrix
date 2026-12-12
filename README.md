# b6_sys-komponents

Black Six Strategie · Deca Omni-Consultant Mensch+KI

Projekt- und Dokumentations-Repository für Dokumentenordnung, Prüfmethoden und Maschinen-Komponenten. Kein Shop, keine laufende Kundenplattform, keine Rechtsberatung und keine Vertretung.

## Status

Nur was real ist:

- Real: Registry, Hash-Kette, Archiv, Index, Prüfmethodik mit 13 Rollen, HTML-Oberflächen
- Real mit Teilen als Stub: CLI
- Dokumentiert: Core, Ingest, Rules, Transport, API, Deploy
- Geplant: Consensus, Recovery, Cluster, Vector

Belegte Zahlen: 94 klassifizierte B6-Einträge, 73 sortierte Dateien, 74 Einträge im Modul-Index, 13 Prüfrollen, 91 und 274 Seiten Dokumentation.

Keine Zertifizierung, keine ISO- oder EU-AI-Act-Konformitätsgarantie, kein WORM-, Kernel- oder Post-Quantum-Laufzeitanspruch ohne Nachweis im Code und in Tests.

## Getesteter Kern

Die Policy-Engine unter `core/runtime-governance/` ist ein kleiner Python-Kern ohne Abhängigkeiten: strikter JSON-Loader, exakte Aktionsnamen, Vorrang deny vor review vor allow, unbekannte Aktionen gehen in review. Sie enthält 5 Regeln: Secrets, Falldaten sowie Gesundheits- und Minderjährigendaten öffentlich deny, Behauptungen ohne Beleg review, normaler Dokumentenindex allow.

Grenze: Die Engine bewertet nur Aktionsnamen. Sie scannt keine Inhalte, erkennt keine Secrets selbst und haengt nur an einem kleinen lokalen FastAPI-Geruests (PHASE4_API.md, HTTP-Schicht nicht laufzeitgetestet). Die Einstufung bleibt Sache des Aufrufers und des Menschen.

Tests lokal, Python 3.12:

```bash
python -B -m unittest discover -s tests/unit -v
```

Stand 2026-12-12: 51 Tests, alle OK (inklusive CALM, Backend-Kern Phase 3, API-Logik Phase 4 und sauberer Registry Architektur-Seite und Streamlit-App-Logik).

Die bereinigte Registry liegt unter `registry/` (114 Einträge: 91 Entitäten, 23 Notebook-Einträge; 98 dokumentiert, 16 geplant, 0 real ohne Code-Beleg). Audit und Zählung: `registry/REGISTRY_AUDIT.md`.

## Streamlit-App

Saubere neue App, `streamlit_app.py` im Repository-Root, einzige externe Abhängigkeit Streamlit. Übersicht mit ehrlichen Zahlen, Registry-Suche und -Filter, Architektur, Policy-Check über die echte Engine, Hash-Werkzeuge mit Sitzungs-Hashkette, CALM-Prüfung. Kein Netzwerk, kein externer Chat, kein Alt-HTML, keine Mock-Erfolge. Die Hashkette lebt nur in der Sitzung, speichert nur Hashes und ist kein WORM.

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Die Logik liegt testbar ohne Streamlit in `sparten/05_oberflaeche/app_logik.py`. Nicht deployt: Für Streamlit Cloud müssen Repository, Branch und Startdatei `streamlit_app.py` erst in den App-Einstellungen gebunden werden.

## Architektur

Sechs Sparten, ehrlicher Status, Geplantes sichtbar getrennt. Ausführlich: [docs/ARCHITEKTUR.md](./docs/ARCHITEKTUR.md).

```mermaid
flowchart LR
  T["Thomas entscheidet"] --> G["Graf von Muse"]
  Q["Quellen: PDF, Drive, Bilder"] --> S2
  subgraph S1["01 Kern"]
    PE["Policy-Engine: 5 Regeln, getestet"]
    REG["Registry: 114 Einträge, Validator"]
    CH["Hashkette, Cache, Parser, CALM: getestet"]
  end
  subgraph S2["02 Dokumente"]
    IN["Eingang, Hash, Metadaten, Index: dokumentiert"]
  end
  subgraph S3["03 Prüfung"]
    RV["13 Prüfrollen: Arbeitsmethode"]
    EV["Primärbeleg vor Behauptung"]
  end
  subgraph S4["04 Archiv"]
    AR["94 Drive-Einträge, 73 sortiert"]
    LB["8 Bibliotheken"]
  end
  subgraph S5["05 Oberfläche"]
    W["Webador live"]
    V["Vercel-Plattform live"]
    API["API-Kern getestet; FastAPI-HTTP nur Syntax"]
  end
  subgraph S6["06 Ausbau - geplant"]
    P["Consensus, Recovery, Cluster, Vector"]
    X["Go/Rust: Experiment"]
  end
  S2 --> S1 --> S3 --> S4 --> S5
  G --> S3
  T -. Freigabe .-> S5
  TESTS["51 Tests grün"] --> S1
  S1 -. nicht integriert .-> S6
```

## Regeln

- Primärbeleg vor Behauptung
- Mensch entscheidet, Maschine bereitet vor
- Keine Fallakten, Gesundheitsdaten oder Daten Minderjähriger in diesem Repository
- Keine Passwörter, API-Schlüssel oder Tokens im Code oder in der Dokumentation

Umgebungsvariablen werden lokal gesetzt, zum Beispiel:

```bash
export GOOGLE_API_KEY="<eigener-schluessel>"
```

## Datenschutz

Siehe [PRIVACY.md](./PRIVACY.md).

## Kontakt

Thomas König · 49477 Ibbenbüren
info@koenigkoeniglegaltechnologieblacksixstrategiedecaomni-co.com

Bitte keine sensiblen Unterlagen unaufgefordert senden.

## Lizenz

Proprietär. Alle Rechte vorbehalten, soweit einzelne Dateien nichts anderes ausweisen.
