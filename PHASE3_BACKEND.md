# Phase 3 — aragon-backend- zerlegt

Stand: 2026-12-12. Read-only Quarantäne, keine Secret-Werte oder Falldaten übernommen.

Echt und getestet in `sparten/01_kern/backend_core.py` (nur Standardbibliothek):
LRU-Cache mit JSON-Schlüsseln und Deep Copies, SHA3-512-Hash-Ketten-Log mit
`verify()`, Blake2b/SHA3-Helfer, AST-Ausdruck ohne eval, reiner Registry-Parser
ohne eingebettete Daten und ohne DB. 30 Tests gesamt, alle OK.

Quelle bleibt: FastAPI-Monolith `main.py` (19 Routen, Schlüssel-/Seal-Prüfung,
Heuristik-Klassen, Neo4j, WebSocket), `render.yaml` (Seal-Klartext, CORS `*`),
eingebettete Registry und DB-Löschung in `ingest-registry.py`, falsch benannte
.db/.json. Kein laufendes Backend, kein WORM: die Kette macht Änderungen nur
erkennbar. Nächster Schritt wäre ein kleines FastAPI-Gerüst nur um diese
getesteten Komponenten, mit Umgebungsvariablen und enger CORS-Liste.
