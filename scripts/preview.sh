#!/usr/bin/env bash
# ローカルで確認する: http://localhost:8000
set -euo pipefail
cd "$(dirname "$0")/../site"
echo "http://localhost:${PORT:-8000}"
python3 -m http.server "${PORT:-8000}"
