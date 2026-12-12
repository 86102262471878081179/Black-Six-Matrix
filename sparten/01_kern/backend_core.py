"""Saubere Backend-Komponenten, Phase 3.

Quelle: aragon-backend- (main.py: LRU-Cache der DeepSeekBooster-Klasse,
SHA3-/Blake2b-Helfer, WALManager, AST-Ausdruck; ingest-registry.py:
Registry-Regex). Bewusst nicht uebernommen: FastAPI-Monolith, Schluessel-
und Seal-Pruefung, CORS, eingebettete Registry-Daten, DB-Loeschung,
Heuristik-/Lore-Klassen, Netzwerk. Nur Standardbibliothek.

Grenze: Die Hash-Kette macht nachtraegliche Aenderungen erkennbar, sie
verhindert sie nicht. Kein WORM, kein Compliance-Nachweis.
"""
from __future__ import annotations

import ast
import copy
import hashlib
import json
import operator
import re
import threading
import time
from collections import OrderedDict
from pathlib import Path
from typing import Any


def blake2b_hex(data: str, size: int = 16) -> str:
    return hashlib.blake2b(str(data).encode("utf-8"), digest_size=size).hexdigest()


def sha3_512_hex(data: str) -> str:
    return hashlib.sha3_512(str(data).encode("utf-8")).hexdigest()


def sha3_256_hex(data: str) -> str:
    return hashlib.sha3_256(str(data).encode("utf-8")).hexdigest()


class LRUCache:
    """Begrenzter, thread-sicherer LRU-Cache mit JSON-Schluesseln und Deep Copies."""

    def __init__(self, max_entries: int = 512) -> None:
        if not isinstance(max_entries, int) or isinstance(max_entries, bool) or max_entries < 1:
            raise ValueError("max_entries must be a positive integer")
        self.max_entries = max_entries
        self._data: OrderedDict[str, Any] = OrderedDict()
        self._lock = threading.RLock()

    @staticmethod
    def make_key(parts: dict[str, Any]) -> str:
        try:
            return json.dumps(parts, sort_keys=True, ensure_ascii=False,
                              separators=(",", ":"), allow_nan=False)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Cache-Parameter muessen gueltige JSON-Werte sein: {exc}") from exc

    def get(self, key: str) -> Any | None:
        with self._lock:
            if key not in self._data:
                return None
            self._data.move_to_end(key)
            return copy.deepcopy(self._data[key])

    def put(self, key: str, value: Any) -> None:
        with self._lock:
            self._data[key] = copy.deepcopy(value)
            self._data.move_to_end(key)
            while len(self._data) > self.max_entries:
                self._data.popitem(last=False)

    def __len__(self) -> int:
        return len(self._data)


class HashChainLog:
    """JSONL-Log mit SHA3-512-Hash-Kette (erkennbar, nicht manipulationssicher)."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self._lock = threading.Lock()
        self._seq, self._last = self._recover()

    def _records(self) -> list[dict[str, Any]]:
        if not self.path.exists():
            return []
        out = []
        for line in self.path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                out.append(json.loads(line))
        return out

    def _recover(self) -> tuple[int, str]:
        records = self._records()
        return (records[-1]["seq"], records[-1]["hash"]) if records else (0, "GENESIS")

    @staticmethod
    def _hash(record: dict[str, Any]) -> str:
        body = {k: v for k, v in record.items() if k != "hash"}
        return hashlib.sha3_512(json.dumps(body, sort_keys=True).encode()).hexdigest()

    def append(self, event: str, payload: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            self._seq += 1
            record = {"seq": self._seq, "ts": time.time(), "event": event,
                      "payload": payload, "prev_hash": self._last}
            record["hash"] = self._hash(record)
            with self.path.open("a", encoding="utf-8") as fh:
                fh.write(json.dumps(record, sort_keys=True) + "\n")
                fh.flush()
            self._last = record["hash"]
            return copy.deepcopy(record)

    def tail(self, n: int = 10) -> list[dict[str, Any]]:
        return self._records()[-n:] if n > 0 else []

    def verify(self) -> bool:
        prev = "GENESIS"
        for i, record in enumerate(self._records(), 1):
            if record.get("seq") != i or record.get("prev_hash") != prev:
                return False
            if record.get("hash") != self._hash(record):
                return False
            prev = record["hash"]
        return True


_VARS = {"A": 1, "T": 2, "G": 3, "C": 4}
_OPS = {ast.Add: operator.add, ast.Sub: operator.sub,
        ast.Mult: operator.mul, ast.Div: operator.truediv}
_PATTERN = re.compile(r"^[ATGC0-9+\-*/()_\s]+$")


def safe_eval_expression(expr: str) -> float:
    """AST-Auswertung nur fuer ATGC, Zahlen und + - * / ( ); kein eval()."""
    if not _PATTERN.match(expr):
        raise ValueError("Ungueltige Zeichen im Ausdruck")

    def ev(node: ast.AST) -> float:
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.Name) and node.id in _VARS:
            return _VARS[node.id]
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            return +ev(node.operand) if isinstance(node.op, ast.UAdd) else -ev(node.operand)
        if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
            return _OPS[type(node.op)](ev(node.left), ev(node.right))
        raise ValueError(f"Unerlaubter Node: {type(node).__name__}")

    return ev(ast.parse(expr, mode="eval"))


_REGISTRY = re.compile(
    r"\[(\d{4})\]\s*([^|]+)\|\s*(\[[^\]]+\])\s*\|\s*(\d+)\[([^\]]+)\]\s*(\d+)\[([^\]]+)\]\s*<\[(\d{4})\]>(.*)"
)


def parse_registry_text(text: str) -> list[dict[str, Any]]:
    """Reiner Registry-Parser: Text rein, Liste raus. Keine Daten, keine DB."""
    entities = []
    for line in text.splitlines():
        match = _REGISTRY.search(line.strip())
        if match:
            entities.append({
                "id": match.group(1), "name": match.group(2).strip(),
                "matrix_formula": match.group(3).strip(),
                "score_1": int(match.group(4)), "trait_1": match.group(5).strip(),
                "score_2": int(match.group(6)), "trait_2": match.group(7).strip(),
                "next_id": match.group(8), "raw_suffix": match.group(9).strip(),
            })
    return entities
