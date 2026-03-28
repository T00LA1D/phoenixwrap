from __future__ import annotations

import json
from pathlib import Path

from .models import Intent


def reconstruct_artifact(source: Path, destination: Path, intent: Intent) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)

    if intent.artifact_type == "text":
        text = source.read_text(encoding=intent.encoding or "utf-8", errors="replace")
        canonical = "\n".join(line.rstrip() for line in text.splitlines()).strip() + "\n"
        destination.write_text(canonical, encoding="utf-8")
        return

    if intent.artifact_type == "json":
        data = json.loads(source.read_text(encoding=intent.encoding or "utf-8"))
        destination.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n", encoding="utf-8")
        return

    if intent.artifact_type == "csv":
        rows = source.read_text(encoding=intent.encoding or "utf-8", errors="replace").splitlines()
        cleaned = [",".join(part.strip() for part in row.split(",")) for row in rows if row.strip()]
        destination.write_text("\n".join(cleaned) + "\n", encoding="utf-8")
        return

    destination.write_bytes(source.read_bytes())
