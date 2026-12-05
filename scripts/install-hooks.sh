#!/usr/bin/env bash
# プッシュ前の機密情報チェック（scripts/check-secrets.py）を git の pre-push フックとして入れる。
# 個人の語（名前、メール、AWSアカウントIDなど）は .git/info/secret-patterns に1行1つの正規表現で書く。
# このファイルは git が送らないので公開されない。
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
hooks="$(git rev-parse --git-path hooks)"
cat > "$hooks/pre-push" <<'HOOK'
#!/bin/sh
# scripts/install-hooks.sh が入れたもの。迂回（--no-verify）しないこと。
exec python3 "$(git rev-parse --show-toplevel)/scripts/check-secrets.py"
HOOK
chmod +x "$hooks/pre-push" scripts/check-secrets.py
patterns="$(git rev-parse --git-path info)/secret-patterns"
[ -f "$patterns" ] || printf '# 1行に1つ、公開してはいけない語の正規表現（大文字小文字は区別しない）\n' > "$patterns"
echo "installed: $hooks/pre-push"
echo "personal patterns: $patterns"
