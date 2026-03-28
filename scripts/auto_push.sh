#!/usr/bin/env bash
set -euo pipefail

# Auto-push helper for PhoenixWrap.
# Supports either:
#   1) Existing authenticated git remote (SSH or credential helper), or
#   2) HTTPS token push via GH_TOKEN / GITHUB_TOKEN.

DEFAULT_REMOTE_URL="https://github.com/T00LA1D/phoenixwrap.git"
REMOTE_NAME="${REMOTE_NAME:-origin}"
TARGET_REMOTE_URL="${PHOENIXWRAP_REMOTE_URL:-$DEFAULT_REMOTE_URL}"
BRANCH="${BRANCH:-$(git rev-parse --abbrev-ref HEAD)}"

echo "[auto-push] remote: ${REMOTE_NAME}"
echo "[auto-push] branch: ${BRANCH}"

if ! git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "[auto-push] error: run inside a git repository" >&2
  exit 1
fi

if ! git remote get-url "${REMOTE_NAME}" >/dev/null 2>&1; then
  git remote add "${REMOTE_NAME}" "${TARGET_REMOTE_URL}"
  echo "[auto-push] added remote ${REMOTE_NAME} -> ${TARGET_REMOTE_URL}"
fi

TOKEN="${GH_TOKEN:-${GITHUB_TOKEN:-}}"

if [[ -n "${TOKEN}" ]]; then
  REMOTE_URL="$(git remote get-url "${REMOTE_NAME}")"
  if [[ "${REMOTE_URL}" =~ ^https://github.com/ ]]; then
    AUTH_URL="${REMOTE_URL/https:\/\/https://${TOKEN}@}"
    echo "[auto-push] pushing with token-authenticated HTTPS URL"
    git push -u "${AUTH_URL}" "${BRANCH}"
    exit 0
  fi
fi

echo "[auto-push] pushing using configured git credentials/ssh"
git push -u "${REMOTE_NAME}" "${BRANCH}"
