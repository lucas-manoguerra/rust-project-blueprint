#!/usr/bin/env bash
set -uo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
mkdir -p reports
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
REPORT="reports/audit-$STAMP.txt"
FAILED=0

run_check() {
  local name="$1"; shift
  printf '\n## %s\n$ %s\n' "$name" "$*" | tee -a "$REPORT"
  "$@" 2>&1 | tee -a "$REPORT"
  local code=${PIPESTATUS[0]}
  if [[ $code -eq 0 ]]; then
    echo "RESULT: PASS" | tee -a "$REPORT"
  else
    echo "RESULT: FAIL (exit $code)" | tee -a "$REPORT"
    FAILED=1
  fi
}
skip_check() {
  printf '\n## %s\nRESULT: SKIP (%s)\n' "$1" "$2" | tee -a "$REPORT"
}

echo "Rust project audit | UTC $STAMP | commit $(git rev-parse HEAD 2>/dev/null || echo unknown)" | tee "$REPORT"
if ! command -v cargo >/dev/null 2>&1; then
  echo "FATAL: cargo is not installed" | tee -a "$REPORT"
  exit 2
fi
rustc --version 2>&1 | tee -a "$REPORT"
cargo --version 2>&1 | tee -a "$REPORT"

run_check "Formatting" cargo fmt --all -- --check
run_check "Clippy" cargo clippy --workspace --all-targets --all-features -- -D warnings
run_check "Tests" cargo test --workspace --all-features
run_check "Documentation tests" cargo test --workspace --doc
run_check "Documentation build" cargo doc --workspace --no-deps

if command -v cargo-deny >/dev/null 2>&1; then
  run_check "Dependency policy" cargo deny check
else
  skip_check "Dependency policy" "cargo-deny is not installed"
fi

printf '\nFINAL: %s\nREPORT: %s\n' "$([[ $FAILED -eq 0 ]] && echo PASS || echo FAIL)" "$REPORT" | tee -a "$REPORT"
exit "$FAILED"
