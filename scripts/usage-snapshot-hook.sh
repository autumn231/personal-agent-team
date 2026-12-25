#!/usr/bin/env bash
# usage-snapshot-hook.sh — pull one official usage snapshot on every official read.
#
# Purpose:
#   Lightweight quota bookkeeping (spec D4.1-D4.2): no per-call ledger; every
#   official read (start of work, Session switch, wrap-up) appends one snapshot
#   to a JSONL file and pairs with publishing to the shared usage view.
#   Circuit-breaker decisions (D4.4) are made from these official readings.
#
# Decoupled by design:
#   This skeleton is bound to no specific tool. Point USAGE_CMD at any command
#   that prints the executor's official usage (a CLI subcommand, an API call
#   wrapped in a script).
#
# Scope:
#   This hook pulls the official reading and appends the snapshot. Publishing
#   the snapshot to the shared usage view is the paired step of the same action
#   (spec D4.1) and MUST validate snapshot freshness (e.g., age <= 10 minutes)
#   and completeness of required reading fields before pushing, failing non-zero
#   on stale or incomplete data.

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
