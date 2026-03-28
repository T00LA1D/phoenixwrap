from __future__ import annotations

import shutil
import subprocess
from dataclasses import dataclass


@dataclass(frozen=True)
class HardeningCheck:
    name: str
    command: list[str]


BASELINE_CHECKS = [
    HardeningCheck("nftables installed", ["nft", "--version"]),
    HardeningCheck("kernel lockdown status", ["cat", "/sys/kernel/security/lockdown"]),
    HardeningCheck("aide available", ["aide", "--version"]),
]


def run_baseline_audit() -> list[tuple[str, bool, str]]:
    results: list[tuple[str, bool, str]] = []
    for check in BASELINE_CHECKS:
        binary = check.command[0]
        if binary != "cat" and shutil.which(binary) is None:
            results.append((check.name, False, f"missing dependency: {binary}"))
            continue

        try:
            output = subprocess.check_output(check.command, stderr=subprocess.STDOUT, text=True).strip()
            results.append((check.name, True, output or "ok"))
        except Exception as exc:  # noqa: BLE001
            results.append((check.name, False, str(exc)))
    return results
