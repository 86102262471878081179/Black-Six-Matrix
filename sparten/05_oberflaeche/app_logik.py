"""Reine Logik der sauberen Streamlit-App, ohne Streamlit importierbar.

Nur getestete Komponenten des Repos: saubere Registry, Policy-Engine,
Backend-Kern (Hashes), CALM-Validator, Architektur-Doku. Kein Netzwerk,
keine Secrets, keine Falldaten, kein Mock. Die Hashkette lebt nur in der
Sitzung (Liste im Speicher), macht Aenderungen erkennbar und ist kein
WORM und keine Signatur.
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import sys
import time
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
REGISTRY = ROOT / "registry" / "clean_registry.json"
MAX_TEXT = 100_000
GENESIS = "GENESIS"

# Belegte Zahlen, gepruefter Stand 2026-12-12 (siehe README.md).
BELEGTE_ZAHLEN = (
    ("Drive-Einträge klassifiziert", 94),
    ("Dateien chronologisch sortiert", 73),
    ("Einträge im Modul-Index", 74),
    ("Prüfrollen (Arbeitsmethode)", 13),
    ("Seiten Regel-Matrix", 91),
    ("Seiten System-Dokumentation", 274),
)

STATUS = (
    ("Registry, Hashkette, Cache, Parser, CALM", "real, getestet"),
    ("Policy-Engine, 5 Regeln", "real, getestet"),
    ("API-Kern", "real, getestet; FastAPI-HTTP nur Syntax"),
    ("Archiv, Index, 8 Bibliotheken", "real"),
    ("CLI", "real mit Teilen als Stub"),
    ("Core, Ingest, Rules, Transport, Deploy", "dokumentiert"),
    ("Consensus, Recovery, Cluster, Vector", "geplant"),
    ("Go/Rust", "Experiment, nicht integriert"),
)


def _load(name: str, path: Path):
    if name in sys.modules:
        return sys.modules[name]
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


_policy = _load("b6_policy_engine", ROOT / "core/runtime-governance/policy_engine.py")
_backend = _load("b6_backend_core", ROOT / "sparten/01_kern/backend_core.py")
_calm = _load("b6_calm_validator", ROOT / "sparten/03_pruefung/b6_calm_validator.py")
architektur = _load("b6_streamlit_architektur",
                    Path(__file__).with_name("streamlit_architektur.py"))
_rules = _policy.load_rules(ROOT / "core/runtime-governance/policy_rules.json")
_engine = _policy.PolicyEngine(_rules)


def load_registry(path: Path = REGISTRY) -> dict[str, Any]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data.get("entries"), list):
        raise ValueError("Registry ohne entries-Liste")
    return data


def registry_counts(entries: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "gesamt": len(entries),
        "typ": dict(Counter(e["type"] for e in entries)),
        "status": dict(Counter(e["status"] for e in entries)),
        "ring": dict(Counter(e["ring"] for e in entries)),
        "mit_beleg": sum(1 for e in entries if e.get("evidence")),
    }


def filter_entries(entries, search="", types=(), statuses=(), rings=(), sources=()):
    """Suche ueber ID, Name und Bereich; leere Filter heissen: alles."""
    needle = search.strip().casefold()
    out = []
    for e in entries:
        if types and e["type"] not in types:
            continue
        if statuses and e["status"] not in statuses:
            continue
        if rings and e["ring"] not in rings:
            continue
        if sources and e["source"] not in sources:
            continue
        if needle and needle not in " ".join(
                str(e.get(k, "")) for k in ("id", "name", "domain")).casefold():
            continue
        out.append(e)
    return out


def policy_actions() -> list[str]:
    return [r.action for r in _rules]


def policy_rules() -> list[dict[str, str]]:
    return [{"id": r.id, "aktion": r.action, "effekt": r.effect,
             "beschreibung": r.description} for r in _rules]


def policy_check(action: str) -> dict[str, Any]:
    return _engine.evaluate(action).to_dict()


def hash_text(text: str) -> dict[str, str]:
    if not isinstance(text, str) or len(text) > MAX_TEXT:
        raise ValueError(f"Text: hoechstens {MAX_TEXT} Zeichen")
    return {"SHA3-256": _backend.sha3_256_hex(text),
            "SHA3-512": _backend.sha3_512_hex(text),
            "Blake2b (16 Byte)": _backend.blake2b_hex(text),
            "SHA-256": hashlib.sha256(text.encode("utf-8")).hexdigest()}


def hash_bytes(data: bytes) -> dict[str, str]:
    return {"SHA-256": hashlib.sha256(data).hexdigest(),
            "SHA3-512": hashlib.sha3_512(data).hexdigest(),
            "Bytes": str(len(data))}


def _record_hash(record: dict[str, Any]) -> str:
    body = {k: v for k, v in record.items() if k != "hash"}
    return hashlib.sha3_512(
        json.dumps(body, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()


def chain_append(records: list[dict[str, Any]], label: str, text: str) -> dict[str, Any]:
    """Sitzungs-Kette: gespeichert wird nur der Hash des Textes, nicht der Text."""
    if not label.strip():
        raise ValueError("Bezeichnung fehlt")
    if len(text) > MAX_TEXT:
        raise ValueError(f"Text: hoechstens {MAX_TEXT} Zeichen")
    record = {"seq": len(records) + 1, "ts": time.time(), "label": label.strip(),
              "content_sha3_512": _backend.sha3_512_hex(text),
              "prev_hash": records[-1]["hash"] if records else GENESIS}
    record["hash"] = _record_hash(record)
    records.append(record)
    return record


def chain_verify(records: list[dict[str, Any]]) -> bool:
    prev = GENESIS
    for i, record in enumerate(records, 1):
        if record.get("seq") != i or record.get("prev_hash") != prev:
            return False
        if record.get("hash") != _record_hash(record):
            return False
        prev = record["hash"]
    return True


def calm_check(identifier: str) -> dict[str, Any]:
    return _calm.B6CALMValidator().validate_identifier(identifier.strip())
