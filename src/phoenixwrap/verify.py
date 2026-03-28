from __future__ import annotations

import hashlib
import json
from pathlib import Path

from .models import VerificationResult


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def _similarity(a: bytes, b: bytes) -> float:
    if not a and not b:
        return 1.0
    longest = max(len(a), len(b), 1)
    matches = sum(1 for x, y in zip(a, b) if x == y)
    return matches / longest


def _semantic_compare(source: Path, reconstructed: Path, score: float) -> bool:
    if source.suffix.lower() == ".json" and reconstructed.suffix.lower() == ".json":
        try:
            left = json.loads(source.read_text(encoding="utf-8"))
            right = json.loads(reconstructed.read_text(encoding="utf-8"))
            return left == right
        except Exception:  # noqa: BLE001
            return score >= 0.80

    return score >= 0.80


def verify_reconstruction(source: Path, reconstructed: Path) -> VerificationResult:
    source_hash = _sha256(source)
    rebuilt_hash = _sha256(reconstructed)
    exact = source_hash == rebuilt_hash

    source_data = source.read_bytes()
    rebuilt_data = reconstructed.read_bytes()
    score = _similarity(source_data, rebuilt_data)
    semantic = _semantic_compare(source, reconstructed, score)

    return VerificationResult(exact_hash_match=exact, semantic_match=semantic, score=score)
