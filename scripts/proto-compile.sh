#!/usr/bin/env bash
set -euo pipefail

# From repo root
ROOT="$(
	cd "$(dirname "${BASH_SOURCE[0]}")/.."
	pwd
)"
PROTO_ROOT="$ROOT/proto"

GO_OUT="$ROOT/gen/go"
PY_OUT="$ROOT/embedder/src/embedder/pb"

mkdir -p "$GO_OUT" "$PY_OUT"

# --- Go: generate all services/types into gen/go ---
protoc \
	-I "$PROTO_ROOT" \
	--go_out="$GO_OUT" \
	--go_opt=module=wikidex \
	--go-grpc_out="$GO_OUT" \
	--go-grpc_opt=module=wikidex \
	$(find "$PROTO_ROOT" -name '*.proto')

# --- Python: generate all services/types for embedder ---
uv run python -m grpc_tools.protoc \
	-I "$PROTO_ROOT" \
	--python_out="$PY_OUT" \
	--grpc_python_out="$PY_OUT" \
	$(find "$PROTO_ROOT" -name '*.proto')
