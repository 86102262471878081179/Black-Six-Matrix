"""Kleines FastAPI-Geruest um api/service.py.

Start lokal:  uvicorn api.app:app --host 127.0.0.1 --port 8000
Env: B6_CORS_ORIGINS (kommagetrennt, kein '*'), B6_CHAIN_PATH (optional).
Keine Authentifizierung, deshalb nur lokal binden; kein oeffentlicher Dienst.
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from api import service

app = FastAPI(title="b6_sys-komponents", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=service.cors_origins(),
                   allow_methods=["GET", "POST"], allow_headers=["Content-Type"])


class PolicyIn(BaseModel):
    action: str = Field(min_length=1, max_length=200)


class HashIn(BaseModel):
    text: str = Field(max_length=service.MAX_TEXT)


@app.get("/health")
def health():
    return service.health()


@app.post("/policy/check")
def policy_check(body: PolicyIn):
    try:
        return service.policy_check(body.action)
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc


@app.post("/hash")
def hash_text(body: HashIn):
    try:
        return service.hash_text(body.text)
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc


@app.get("/chain/verify")
def chain_verify():
    return service.chain_verify()
