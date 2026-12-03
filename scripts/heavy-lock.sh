#!/usr/bin/env bash
# heavy-lock.sh — blocking mutual-exclusion lock for heavy jobs on a small build machine.
#
# Purpose:
#   Builds, screenshot rendering, and long executor tasks share one lock, so
#   heavy jobs run strictly one at a time instead of contending for CPU and RAM.
#
# Usage:
#   heavy-lock.sh <command> [args...]
#   Example: heavy-lock.sh ./gradlew assembleRelease
#
# Notes:
#   - flock(1) on a dedicated file descriptor provides blocking mutual
#     exclusion on Linux. The lock does not guarantee acquisition order;
#     it guarantees serialization only.
#   - Wrap ONLY the leaf-level heavy command itself. NEVER nest lock calls:
#     if an outer command already runs under this lock, an inner invocation
#     opens a new descriptor and blocks on the lock held by its own caller,
#     deadlocking against itself.
#   - The lock is released automatically when the wrapped command exits,
#     including on failure.
#   - Set HEAVY_LOCK_FILE to override the lock file path.

set -euo pipefail

# Lock file: keep it on a persistent local disk.
LOCK_FILE="${HEAVY_LOCK_FILE:-$HOME/.cache/heavy.lock}"
mkdir -p "$(dirname "$LOCK_FILE")"

if [ "$#" -eq 0 ]; then
  echo "usage: $0 <command> [args...]" >&2
  exit 2
fi

# Open a dedicated file descriptor for the lock file.
exec 9>"$LOCK_FILE"

# Block until the lock is free.
echo "[heavy-lock] waiting for lock: $*" >&2
flock 9
echo "[heavy-lock] lock acquired, running: $*" >&2

# Run the wrapped command; its exit code becomes this script's exit code.
set +e
"$@"
rc=$?
set -e

# Release explicitly (closing the descriptor would also release it).
flock -u 9
exec 9>&-
echo "[heavy-lock] done (exit $rc)" >&2
exit "$rc"
