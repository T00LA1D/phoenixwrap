from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

from .intents import infer_intent
from .models import WrapResult
from .reconstruct import reconstruct_artifact
from .verify import verify_reconstruction


def wrap_file(source: Path, output_dir: Path) -> WrapResult:
    source = source.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    intent = infer_intent(source)
    reconstructed_path = output_dir / f"{source.stem}.rebuilt{source.suffix}"
    reconstruct_artifact(source=source, destination=reconstructed_path, intent=intent)

    verification = verify_reconstruction(source=source, reconstructed=reconstructed_path)

    report_path = output_dir / f"{source.name}.report.json"
    report = {
        "source": str(source),
        "reconstructed": str(reconstructed_path),
        "intent": {"artifact_type": intent.artifact_type, "encoding": intent.encoding},
        "verification": {
            "exact_hash_match": verification.exact_hash_match,
            "semantic_match": verification.semantic_match,
            "score": verification.score,
            "accepted": verification.accepted,
        },
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    return WrapResult(source=source, reconstructed=reconstructed_path, report_path=report_path, verification=verification)
