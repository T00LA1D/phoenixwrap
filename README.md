# PhoenixWrap  
**Always-On Intent-Verified Reconstruction Security**

Universal zero-trust content verification for the modern operating system.

**Created by** LowC (Carlos)  
**Powered by** Siren Logix  

## Philosophy
PhoenixWrap is not a tool you run—it's the operating system's immune system. Every external interaction is automatically intercepted, wrapped, reconstructed from intent, verified, and either reborn clean or destroyed. No trust in externals. No lingering exposure. Only self-authored reality survives.

## Current Implementation (v0.1 PoC)
This repository now includes a working Python PoC that implements:
- Intent inference by artifact type (text/json/csv/binary)
- Canonical reconstruction into isolated output directories
- Verification using SHA-256 and semantic similarity scoring
- JSON report generation for each wrapped artifact
- Baseline hardening audit command (nftables/lockdown/AIDE availability)

## Quick Start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
```

Wrap and verify a file:
```bash
phoenixwrap wrap-file ./example.json --out ./.phoenixwrap
```

Verify two artifacts directly:
```bash
phoenixwrap verify ./original.bin ./rebuilt.bin
```

Run hardening audit:
```bash
phoenixwrap hardening-audit
```

Run tests:
```bash
pytest
```


## Auto Push
Use the repository helper to auto-configure/push the active branch:

```bash
./scripts/auto_push.sh
```

If you use a GitHub token, export one of these first:

```bash
export GH_TOKEN=your_token_here
# or
export GITHUB_TOKEN=your_token_here
./scripts/auto_push.sh
```

Optional overrides:
- `PHOENIXWRAP_REMOTE_URL` (custom remote URL)
- `REMOTE_NAME` (default: `origin`)
- `BRANCH` (default: current branch)

## Core Features
- Always-on interception (roadmap: kernel/netfilter/eBPF)
- Secure wrap isolation (roadmap: cgroups + namespaces)
- Intent-driven reconstruction
- Perfect equivalence verification (with semantic fallbacks)
- Baseline hardening checks

## Whitepaper
See [phoenixwrap-whitepaper.md](phoenixwrap-whitepaper.md) for full technical overview.

Stars, forks, and contributions welcome.  
Let's build the most secure OS addon ever.

Created by LowC (Carlos)  
Powered by Siren Logix
