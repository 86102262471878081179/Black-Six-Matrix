# 01 Kern

Regeln, Identität, Registry, Chain, CLI.

| Teil | Status |
|---|---|
| Policy-Engine (deny/review/allow, strikter JSON-Loader) | real und lokal getestet: 10 Unit-Tests OK (2026-12-12); eingecheckte Policy ist leer (0 Regeln) |
| Agenten-Registry | real als Loader, 5 Unit-Tests OK; 1 Eintrag mit Status planned |
| Registry und Hash-Kette (b6ctl, Go) | real lokal, CLI mit Teilen als Stub |
| FastAPI-Backend (aragon-backend-) | real als Code, ungetestet bis auf Cache-Tests |
| Go- und Rust-Server (-b6-core-infrastructure) | real als Code, ungetestet, Layout zu bereinigen |

Entschieden: Python, FastAPI als einziges Backend, Go/Rust nur Experiment. Phase 1 (Policy-Engine, Registry, Tests) liegt geprüft im Staging-Root; Details in `../../PHASE1_POLICY_ENGINE.md`. Kein weiterer Code wurde ungeprüft hierher kopiert.
