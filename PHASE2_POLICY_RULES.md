# Phase 2 — Echte Policy-Regeln, Tests und CI

Stand: 2026-12-12. Nur lokal unter `~/workspace/b6_sys/github/revolution/`; nichts gepusht, gelöscht oder archiviert, keine GitHub-Zugriffe.

## Engine, kurz

`core/runtime-governance/policy_engine.py`, nur Standardbibliothek. Strikter JSON-Loader (exakte Schlüssel, keine doppelten Keys oder Regel-IDs, kebab-case-IDs, Effekte nur allow/deny/review), Abgleich über exakte, case-sensitive Aktionsnamen, Vorrang deny vor review vor allow, unbekannte Aktion geht in review. Es gibt keine Bedingungen, Kontexte oder Platzhalter — die Bedingung muss im Aktionsnamen stehen.

## Neue Regeln

`core/runtime-governance/policy_rules.json`, vorher 0, jetzt 5 Regeln:

| Aktion | Effekt |
|---|---|
| `publish_secrets_publicly` | deny |
| `publish_case_data_publicly` | deny |
| `publish_health_or_minor_data_publicly` | deny |
| `publish_claim_without_evidence` | review |
| `build_document_index` | allow |

## Tests

In `tests/unit/test_policy_engine.py` je ein Test pro Regel gegen die eingecheckte Policy, dazu unbekannte Aktion bleibt review. Der alte Test auf eine leere Policy wurde ersetzt.

Python 3.12.3, leere Umgebung, kein Bytecode:

```bash
env -i PATH=/usr/local/bin:/usr/bin:/bin HOME=/tmp PYTHONDONTWRITEBYTECODE=1 \
  python3 -B -m unittest discover -s tests/unit -v
```

Ergebnis: **20 Tests, alle OK** (15 Policy-Engine, 5 Agenten-Registry), 0,005 s. CLI-Rauchtests: Secrets deny, Claim ohne Beleg review, Dokumentenindex allow, jeweils mit der erwarteten Regel-ID.

## CI

`.github/workflows/python-tests.yml`: nur diese Python-Unit-Tests auf Python 3.12 bei Push und Pull Request, `contents: read`, keine Secrets, kein Deploy. YAML lokal geparst; ein echter Actions-Lauf steht aus, solange nichts gepusht ist.

## Ehrliche Grenzen

Die Engine bewertet nur Aktionsnamen. Sie scannt keine Inhalte, erkennt keine Secrets oder Falldaten selbst, blockiert keinen Push und ist noch in kein Backend eingebunden. `build_document_index` ist nur so sicher wie die Einstufung des Aufrufers. Kein Governance-System, kein Compliance-Nachweis, keine Zertifizierung.

Nächster Schritt bleibt die Repo-Auswahl für Muse und die Schlüsselrotation; erst danach Push und erster echter CI-Lauf.
