#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# ---------- Cleanup handler ----------
PIDS=()

cleanup() {
  echo ""
  echo "[dev] Shutting down services..."

  # Kill all tracked PIDs
  for pid in "${PIDS[@]}"; do
    if kill -0 "$pid" 2>/dev/null; then
      kill "$pid" 2>/dev/null || true
    fi
  done

  # Also kill any remaining air/uvicorn processes
  pkill air 2>/dev/null || true
  pkill uvicorn 2>/dev/null || true

  echo "[dev] All services stopped."
  exit 0
}

trap cleanup EXIT INT TERM

# ---------- Load dev env ----------
if [ -f "${ROOT_DIR}/.env.dev" ]; then
  echo "[dev] Loading .env.dev..."
  set -a
  # shellcheck disable=SC1090
  source "${ROOT_DIR}/.env.dev"
  set +a
else
  echo "[dev] WARNING: .env.dev not found"
fi

# ---------- Tool checks ----------
check_tool() {
  if ! command -v "$1" >/dev/null 2>&1; then
    echo "error: $1 not installed."
    exit 1
  fi
}

check_tool air
check_tool python3
check_tool uv

# ---------- Helpers ----------
start_go_service() {
  local name="$1"
  local dir="$2"

  echo "[dev] Starting Go service '${name}' from ${dir}..."
  (
    cd "${ROOT_DIR}/${dir}"
    air
  ) &

  local pid=$!
  PIDS+=("$pid")
  echo "  -> ${name} PID: $pid"
}

start_embedder() {
  echo "[dev] Starting embedder on ${EMBEDDER_URL}:${EMBEDDER_PORT}..."

  (
    cd "${ROOT_DIR}/embedder"
    uv run uvicorn embedder.main:app \
      --host "${EMBEDDER_HOST}" \
      --port "${EMBEDDER_PORT}" \
      --reload
  ) &

  local pid=$!
  PIDS+=("$pid")
  echo "  -> embedder PID: $pid"
}

# ---------- Start everything ----------
start_embedder
start_go_service "indexer"  "indexer"
start_go_service "ingester" "ingester"
start_go_service "llm"      "llm"
start_go_service "rag"      "rag"
start_go_service "gateway"  "gateway"

echo ""
echo "[dev] All dev services started."
echo "[dev] Press Ctrl+C to stop all services"
echo "[dev] Remember to run Qdrant via:"
echo "      docker compose -f docker-compose.base.yml up"
echo ""

# Wait for all background processes
wait
