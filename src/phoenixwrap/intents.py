from __future__ import annotations

from pathlib import Path

from .models import Intent


EXTENSION_TO_TYPE = {
    ".txt": "text",
    ".md": "text",
    ".json": "json",
    ".csv": "csv",
    ".yml": "text",
    ".yaml": "text",
}


def infer_intent(path: Path) -> Intent:
    artifact_type = EXTENSION_TO_TYPE.get(path.suffix.lower(), "binary")
    if artifact_type in {"text", "json", "csv"}:
        return Intent(artifact_type=artifact_type, encoding="utf-8")
    return Intent(artifact_type=artifact_type)
