# Phase 4 — kleines FastAPI-Gerüst

Nur getestete Komponenten: `GET /health`, `POST /policy/check` (exakte
Aktionsnamen), `POST /hash` (SHA3/Blake2b, max. 100.000 Zeichen),
`GET /chain/verify` (nur konfigurierte JSONL-Kette, gibt keine Inhalte aus).

`api/service.py` ist reine Standardbibliothek und ohne FastAPI getestet;
`api/app.py` ist die dünne FastAPI-Schicht. FastAPI war in der Bauumgebung
nicht installiert, die HTTP-Schicht ist daher nur syntaxgeprüft, nicht
laufzeitgetestet. Abhängigkeiten: `api/requirements.txt`.

Env: `B6_CORS_ORIGINS` kommagetrennt, `*` wird abgelehnt, Standard nur
localhost:8501; `B6_CHAIN_PATH` optional. Keine Authentifizierung, keine
Secrets, keine Falldaten, keine DB — nur lokal binden:
`uvicorn api.app:app --host 127.0.0.1 --port 8000`
