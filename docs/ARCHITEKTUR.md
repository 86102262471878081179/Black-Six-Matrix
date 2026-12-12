# Architektur — b6_sys-komponents

Geprüfter Stand 2026-12-12. Eine Karte für alles: sechs Sparten, ehrlicher
Status, Geplantes sichtbar getrennt. Kein laufendes Kunden-Backend, keine
Zertifizierung, kein Laufzeitanspruch ohne Nachweis in Code und Tests.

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
  TESTS["43 Tests grün"] --> S1
  S1 -. nicht integriert .-> S6
```

## Lesart

- Der Fluss läuft von den Quellen über Dokumente, Kern und Prüfung ins Archiv
  und erst dann auf eine Oberfläche. Veröffentlicht wird nur mit Freigabe.
- „Getestet" heißt: Code im Repository plus grüne Unit-Tests (Stand
  2026-12-12: 43 Tests). Die FastAPI-HTTP-Schicht ist ausdrücklich nur
  syntaxgeprüft, nicht laufzeitgetestet.
- Sparte 06 ist geplant beziehungsweise Experiment und nicht in den Kern
  integriert.
- Registry-Stand: 114 Einträge, 98 dokumentiert, 16 geplant, 0 als „real"
  ohne Code-Beleg (siehe `../registry/REGISTRY_AUDIT.md`).
