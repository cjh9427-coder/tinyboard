#!/usr/bin/env bash
# Prove scripts/check.sh fails closed on broken trees and passes on a clean one.
# Builds a PATH with no rg, which used to make the content scan fail open.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CHECK_SRC="$ROOT/scripts/check.sh"
FAILS=0
WORK=$(mktemp -d)
NPATH="$WORK/nopath"
mkdir -p "$NPATH"
for bin_dir in /usr/bin /bin /usr/sbin; do
  [ -d "$bin_dir" ] || continue
  for bin_path in "$bin_dir"/*; do
    [ -e "$bin_path" ] || continue
    name=$(basename "$bin_path")
    [ "$name" = "rg" ] && continue
    [ -e "$NPATH/$name" ] || ln -s "$bin_path" "$NPATH/$name"
  done
done
if PATH="$NPATH" command -v rg >/dev/null 2>&1; then
  echo "FAIL sandbox still has rg"
  exit 1
fi

new_tree() {
  local dir="$1"
  mkdir -p "$dir/scripts"
  cp "$CHECK_SRC" "$dir/scripts/check.sh"
  printf '# tinyboard\n' > "$dir/README.md"
}

run_expect() {
  local name="$1" expect="$2" dir="$3"
  local out rc
  out=$(mktemp)
  set +e
  PATH="$NPATH" bash "$dir/scripts/check.sh" >"$out" 2>&1
  rc=$?
  set -e
  if [ "$rc" -eq "$expect" ]; then
    printf 'PASS %s (exit %s)\n' "$name" "$rc"
  else
    printf 'FAIL %s expected %s got %s\n' "$name" "$expect" "$rc"
    cat "$out"
    FAILS=$((FAILS + 1))
  fi
  rm -f "$out"
}

# Clean tree, scanner binary rg absent. Must pass.
clean="$WORK/clean"
new_tree "$clean"
printf '# tinyboard\n\nEdit this repository on a feature branch.\n' > "$clean/AGENTS.md"
printf 'The word token appears here without an assigned secret.\n' > "$clean/note.txt"
run_expect clean 0 "$clean"

# A NUL byte used to make grep -I skip the file and pass.
nul="$WORK/nul"
new_tree "$nul"
printf 'pair %s%s\0\n' 'ETH' 'USDT' > "$nul/note.txt"
run_expect nul-symbol 1 "$nul"

nul_clean="$WORK/nul-clean"
new_tree "$nul_clean"
printf 'hello\0world\n' > "$nul_clean/note.txt"
run_expect nul-clean 0 "$nul_clean"

# Trading symbol. Must fail even though rg is not on PATH.
symbol="$WORK/symbol"
new_tree "$symbol"
printf 'pair %s%s\n' 'ETH' 'USDT' > "$symbol/note.txt"
run_expect symbol 1 "$symbol"

# Playlist link, assembled so this file itself is not a hit.
video="$WORK/video"
new_tree "$video"
printf 'https://www.youtube.com/%s?list=abc\n' 'playlist' > "$video/note.txt"
run_expect video 1 "$video"

# Credential assignment. A bare mention is a different tree and must pass.
cred="$WORK/cred"
new_tree "$cred"
printf '%s = "%s"\n' 'api_key' 'abcdefgh1234' > "$cred/note.txt"
run_expect cred-assign 1 "$cred"

mention="$WORK/mention"
new_tree "$mention"
printf 'Configure api_key before running.\n' > "$mention/note.txt"
run_expect cred-mention 0 "$mention"

dotenv="$WORK/dotenv"
new_tree "$dotenv"
: > "$dotenv/.env"
run_expect dotenv 1 "$dotenv"

labels="$WORK/labels"
new_tree "$labels"
: > "$labels/labels.sqlite"
run_expect labels-db 1 "$labels"

long_agents="$WORK/long-agents"
new_tree "$long_agents"
seq 1 41 | sed 's/^/line /' > "$long_agents/AGENTS.md"
run_expect agents-41 1 "$long_agents"

short_agents="$WORK/short-agents"
new_tree "$short_agents"
seq 1 40 | sed 's/^/line /' > "$short_agents/AGENTS.md"
run_expect agents-40 0 "$short_agents"

bad_py="$WORK/bad-py"
new_tree "$bad_py"
printf 'def broke(:\n' > "$bad_py/broke.py"
run_expect py-syntax 1 "$bad_py"

# The real tree, ordinary PATH, must pass.
real_out=$(mktemp)
set +e
bash "$CHECK_SRC" >"$real_out" 2>&1
real_rc=$?
set -e
if [ "$real_rc" -eq 0 ]; then
  printf 'PASS real-tree (exit 0)\n'
else
  printf 'FAIL real-tree expected 0 got %s\n' "$real_rc"
  cat "$real_out"
  FAILS=$((FAILS + 1))
fi
rm -f "$real_out"
rm -rf "$WORK"

printf 'fixture failures: %s\n' "$FAILS"
[ "$FAILS" -eq 0 ]
