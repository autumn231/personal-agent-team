#!/usr/bin/env bash
# usage-snapshot-hook.sh — pull one official usage snapshot after each executor use.
#
# Purpose:
#   Lightweight quota bookkeeping (spec D4): no per-call ledger; one snapshot
#   after each use, appended to a JSONL file. Circuit-breaker decisions (D4)
#   are made from these readings.
#
# Decoupled by design:
#   This skeleton is bound to no specific tool. Point USAGE_CMD at any command
#   that prints the executor's official usage (a CLI subcommand, an API call
#   wrapped in a script).
#
# Scope:
#   This hook only pulls the reading and appends the snapshot. Publishing
#   the snapshot to the usage page is a separate step of the same closing
#   action (spec D4.1) and is not performed here.

set -euo pipefail

# Command that prints the official usage reading (text or JSON) to stdout.
# It runs through bash -c, so arguments and pipes are permitted. Security
# premise: USAGE_CMD is trusted configuration set by the operator; it must
# never be populated from untrusted input.
USAGE_CMD="${USAGE_CMD:-<YOUR_USAGE_COMMAND>}"

if [ "$USAGE_CMD" = "<YOUR_USAGE_COMMAND>" ]; then
  echo "[usage-snapshot] error: USAGE_CMD is not set — point it at the command that prints the official usage reading (see the header of this script)" >&2
  exit 2
fi

# Snapshot store: one JSON object per line, append-only.
SNAPSHOT_FILE="${SNAPSHOT_FILE:-$HOME/.local/share/usage-snapshots.jsonl}"
mkdir -p "$(dirname "$SNAPSHOT_FILE")"

# Pull the reading (via bash -c; security premise above).
reading="$(bash -c "$USAGE_CMD")"

# Append one snapshot record with a UTC timestamp.
printf '{"ts":"%s","reading":%s}\n' \
  "$(date -u +%Y-%m-%dT%H:%M:%SZ)" \
  "$(printf '%s' "$reading" | python3 -c 'import json,sys
raw = sys.stdin.read()
try:
    print(json.dumps(json.loads(raw), ensure_ascii=False))
except Exception:
    print(json.dumps(raw, ensure_ascii=False))')" \
  >> "$SNAPSHOT_FILE"

echo "[usage-snapshot] appended to $SNAPSHOT_FILE"
