from __future__ import annotations

import argparse
import json
from pathlib import Path

from .hardening import run_baseline_audit
from .service import wrap_file
from .verify import verify_reconstruction


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="phoenixwrap", description="Intent-verified reconstruction PoC")
    sub = parser.add_subparsers(dest="command", required=True)

    wrap_cmd = sub.add_parser("wrap-file", help="Reconstruct and verify a file")
    wrap_cmd.add_argument("source", type=Path)
    wrap_cmd.add_argument("--out", type=Path, default=Path(".phoenixwrap"))

    verify_cmd = sub.add_parser("verify", help="Verify source and reconstructed files")
    verify_cmd.add_argument("source", type=Path)
    verify_cmd.add_argument("rebuilt", type=Path)

    sub.add_parser("hardening-audit", help="Run local hardening baseline checks")
    return parser


def main() -> None:
    parser = _build_parser()
    args = parser.parse_args()

    if args.command == "wrap-file":
        result = wrap_file(source=args.source, output_dir=args.out)
        print(json.dumps({
            "source": str(result.source),
            "reconstructed": str(result.reconstructed),
            "report": str(result.report_path),
            "accepted": result.verification.accepted,
            "score": result.verification.score,
        }, indent=2))
        return

    if args.command == "verify":
        verification = verify_reconstruction(source=args.source, reconstructed=args.rebuilt)
        print(json.dumps({
            "exact_hash_match": verification.exact_hash_match,
            "semantic_match": verification.semantic_match,
            "score": verification.score,
            "accepted": verification.accepted,
        }, indent=2))
        return

    if args.command == "hardening-audit":
        rows = run_baseline_audit()
        print(json.dumps([
            {"name": name, "ok": ok, "details": details}
            for name, ok, details in rows
        ], indent=2))
        return


if __name__ == "__main__":
    main()
