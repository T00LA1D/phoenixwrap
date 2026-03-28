from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Intent:
    artifact_type: str
    encoding: str | None = None


@dataclass(frozen=True)
class VerificationResult:
    exact_hash_match: bool
    semantic_match: bool
    score: float

    @property
    def accepted(self) -> bool:
        return self.exact_hash_match or self.semantic_match


@dataclass(frozen=True)
class WrapResult:
    source: Path
    reconstructed: Path
    report_path: Path
    verification: VerificationResult
