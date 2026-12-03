#!/usr/bin/env bash
# testlab-smoke.sh — one fixed cloud real-device smoke round before each release.
#
# Purpose:
#   Run one fixed smoke round (robo or instrumentation) on a cloud device
#   testing platform (e.g., Firebase Test Lab) with ONE fixed device
#   configuration, so results stay comparable across releases.
#
# Before running:
#   - Fill in every <PLACEHOLDER> below (or export the variables).
#   - The gcloud CLI is installed and authenticated on the build machine.
#   - Free-tier real-device runs are limited per day (consult the official
#     quota); keep runs in reserve for retests instead of consuming the
#     allocation on debugging.

set -euo pipefail

# --- Configuration (placeholders) ---
PROJECT_ID="${TESTLAB_PROJECT_ID:-<YOUR_PROJECT_ID>}"
APP_APK="${TESTLAB_APP_APK:-<PATH_TO_APP_APK>}"
TEST_APK="${TESTLAB_TEST_APK:-}"            # optional: instrumentation test APK
ROBO_SCRIPT="${TESTLAB_ROBO_SCRIPT:-}"      # optional: directed robo script (JSON)
DEVICE_MODEL="${TESTLAB_DEVICE_MODEL:-<DEVICE_MODEL>}"
DEVICE_VERSION="${TESTLAB_DEVICE_VERSION:-<ANDROID_API_LEVEL>}"
LOCALE="${TESTLAB_LOCALE:-<LOCALE>}"        # e.g. en_US
RESULTS_DIR="${TESTLAB_RESULTS_DIR:-<RESULTS_DIR>}"

# --- Placeholder and tool guards ---
# Refuse to run with unfilled placeholders: the remote error for a literal
# "<YOUR_PROJECT_ID>" is far harder to read than this message.
for var in PROJECT_ID APP_APK DEVICE_MODEL DEVICE_VERSION LOCALE RESULTS_DIR; do
  value="${!var}"
  if [ -z "$value" ] || [ "${value#*<}" != "$value" ] || [ "${value#*>}" != "$value" ]; then
    echo "[testlab-smoke] error: $var is unset or still a placeholder — fill in every <PLACEHOLDER> above (or export the TESTLAB_* variables) first" >&2
    exit 2
  fi
done
if ! command -v gcloud >/dev/null 2>&1; then
  echo "[testlab-smoke] error: gcloud CLI not found on PATH — install and authenticate it on the build machine first" >&2
  exit 2
fi

# --- Smoke round ---
# One device, portrait orientation, fixed locale.
# The argument list is built as a bash array so that paths containing spaces
# are never word-split.
ARGS=(
  --project "$PROJECT_ID"
  --app "$APP_APK"
  --device "model=${DEVICE_MODEL},version=${DEVICE_VERSION},locale=${LOCALE},orientation=portrait"
  --results-dir "$RESULTS_DIR"
  --timeout 15m
)

# gcloud treats --type robo and --test as mutually exclusive; select exactly
# one mode.
if [ -n "$TEST_APK" ]; then
  # Instrumentation run: state the type explicitly and pass the test APK
  # through --test.
  ARGS+=(--type instrumentation --test "$TEST_APK")
elif [ -n "$ROBO_SCRIPT" ]; then
  # Directed robo: the type stays robo and the script is passed through
  # --robo-script, never through --test.
  ARGS+=(--type robo --robo-script "$ROBO_SCRIPT")
else
  # Plain robo crawl.
  ARGS+=(--type robo)
fi

gcloud firebase test android run "${ARGS[@]}"

# Record in the Smoke Round result: the run/matrix ID, the verdict, and the
# failure screenshot locations.
echo "[testlab-smoke] done. Record the matrix ID, verdict and screenshot locations in the Smoke Round result."
