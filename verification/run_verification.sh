#!/bin/sh
set -eu

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

echo "=== 1. Quotient & Full-Expansion Verification (Q5..Q25) ==="
python3 "$SCRIPT_DIR/verify_quotient.py" \
    "$ROOT_DIR/certificates/Q5.json" \
    "$ROOT_DIR/certificates/Q7.json" \
    "$ROOT_DIR/certificates/Q8.json" \
    "$ROOT_DIR/certificates/Q9.json" \
    "$ROOT_DIR/certificates/Q10.json" \
    "$ROOT_DIR/certificates/Q11.json" \
    "$ROOT_DIR/certificates/Q12.json" \
    "$ROOT_DIR/certificates/Q15.json" \
    "$ROOT_DIR/certificates/Q17.json" \
    "$ROOT_DIR/certificates/Q21.json" \
    "$ROOT_DIR/certificates/Q25.json"

echo ""
echo "=== 2. Python Leaf-Stripping Full-Graph Verification (Q5..Q12) ==="
for dk in "5 4" "7 5" "8 6" "9 7" "10 7" "11 8" "12 8"; do
    set -- $dk
    python3 "$SCRIPT_DIR/verify_small.py" acyclic "$1" "$2" "$ROOT_DIR/certificates/Q$1.txt"
done

echo ""
echo "=== 3. C++20 Direct Full-Graph DSU Verification (Q5..Q25, up to 419,430,400 edges) ==="
${CXX:-clang++} -std=c++20 -O3 -Wall -Wextra "$SCRIPT_DIR/verify_full.cpp" -o "$TMP_DIR/verify_full"
for dk in "5 4" "7 5" "8 6" "9 7" "10 7" "11 8" "12 8" "15 10" "17 12" "21 14" "25 16"; do
    set -- $dk
    if [ "$1" -lt 15 ]; then
        python3 -c 'import sys; sys.stdout.buffer.write(bytes(map(int, sys.stdin.read().split())))' \
            < "$ROOT_DIR/certificates/Q$1.txt"
    else
        gzip -dc "$ROOT_DIR/certificates/Q$1.bin.gz"
    fi | "$TMP_DIR/verify_full" "$1" "$2"
done

echo ""
echo "=== 4. Hostile Negative Controls (Python + C++20) ==="
python3 "$SCRIPT_DIR/negative_controls.py" "$TMP_DIR/verify_full"

echo ""
echo "=== ALL VERIFICATION CHECKS PASSED ==="
