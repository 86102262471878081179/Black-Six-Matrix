# Saubere Registry — Audit

Quellen: zwei am 2026-12-12 im Chat gepostete Register. Rohdaten wurden nicht als Datei gespeichert; keine Seals, Hashwerte, Links, Icons oder Mojibake übernommen.

## Zählung CSV (201 Zeilen)
- 0000–0100: 101 eigenständige Einträge
- 0101–0200: 100 Zeilen = 10 Vorlagen × 10 Wiederholungen (90 reine Duplikate)
- Ausgeschlossen: 10 eigenständige Einträge (Fall-/Akten-, Polizei-, Personen-, Minderjährigen-, Biometrie-/Identitätsbezug) plus der gesamte fallnahe Vorlagenblock (10 Vorlagen, Kategorien: Fall, Gesundheit, Soziales, Minderjährige, allgemeine Rechtsmodule im selben Block)
- Übernommen: 91 Entitäten

## Zählung JSON (86 Datensätze)
- NB-001 bis NB-073 plus 13 benannte ab NB-077; NB-074 bis NB-076 fehlen
- 62 leere Pending-Slots (NB-012 bis NB-073), nur Kapazitätsnotiz, keine Einträge
- 24 benannte Notebook-Einträge; Summary und Ring-Breakdown sind veraltet (Summe 73)
- Pinned nachgezählt: 15 ACTIVE_PINNED (Summary nennt 11), 9 ACTIVE_LOCKED, 62 Pending
- Ausgeschlossen: 1 Eintrag mit persönlichem Aktivitätsbezug
- Übernommen: 23 Notebooks. Das sind Registry-Einträge, keine physischen Knoten; Existenz der Notebooks wurde nicht live verifiziert.

## Ergebnis
- 114 Einträge: 91 Entitäten, 23 Notebooks
- Status: 98 dokumentiert, 16 geplant, 0 real, 0 unbelegt als Einzelstatus
- „Real“ wurde nirgends vergeben: keine eindeutige Zuordnung zu getesteten Komponenten im Staging; Evidence-Felder leer
- 9 eindeutige mögliche Matches zwischen den Quellen nur markiert, nicht verschmolzen
- Stärke-, Versions-, Siegel- und Zertifizierungsangaben der Quellen nicht übernommen (gesetzt, nicht gemessen)

Validator: `validate_registry.py`; Tests in `tests/unit/test_clean_registry.py`.
