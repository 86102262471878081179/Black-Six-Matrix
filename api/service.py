"""Reine API-Logik ohne FastAPI: nur getestete Phase-1/3-Komponenten.

Kein Netzwerk, keine Secrets, keine Falldaten, keine DB. Die Policy bewertet
exakte Aktionsnamen und scannt keine Inhalte; Hashes sind keine Signatur.
"""
from __future__ import annotations

import importlib.util
import os
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
MAX_TEXT = 100_000


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


_policy = _load("b6_policy_engine", ROOT / "core/runtime-governance/policy_engine.py")
_backend = _load("b6_backend_core", ROOT / "sparten/01_kern/backend_core.py")
_engine = _policy.PolicyEngine(
    _policy.load_rules(ROOT / "core/runtime-governance/policy_rules.json"))


def cors_origins(raw: str | None = None) -> list[str]:
    """Enge CORS-Liste aus B6_CORS_ORIGINS; '*' wird abgelehnt."""
    value = os.environ.get("B6_CORS_ORIGINS", "") if raw is None else raw
    origins = [o.strip() for o in value.split(",") if o.strip()]
    if "*" in origins:
        raise ValueError("CORS '*' ist nicht erlaubt; Origins einzeln nennen")
    return origins or ["http://127.0.0.1:8501", "http://localhost:8501"]


def health() -> dict[str, Any]:
    return {"status": "ok", "service": "b6_sys-komponents",
            "components": ["policy", "hash", "chain-verify"]}


def policy_check(action: str) -> dict[str, Any]:
    return _engine.evaluate(action).to_dict()


def hash_text(text: str) -> dict[str, Any]:
    if not isinstance(text, str) or len(text) > MAX_TEXT:
        raise ValueError(f"text muss ein String mit hoechstens {MAX_TEXT} Zeichen sein")
    return {"sha3_256": _backend.sha3_256_hex(text),
            "sha3_512": _backend.sha3_512_hex(text),
            "blake2b_16": _backend.blake2b_hex(text)}


def chain_verify(path: str | Path | None = None) -> dict[str, Any]:
    """Prueft nur die per B6_CHAIN_PATH konfigurierte JSONL-Kette, liest keine Inhalte aus."""
    target = path if path is not None else os.environ.get("B6_CHAIN_PATH")
    if not target:
        return {"configured": False, "valid": None}
    p = Path(target)
    if not p.is_file():
        return {"configured": True, "valid": False, "records": 0, "error": "file_not_found"}
    log = _backend.HashChainLog(p)
    return {"configured": True, "valid": log.verify(), "records": len(log._records())}
