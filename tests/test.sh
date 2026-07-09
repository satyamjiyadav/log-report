#!/bin/bash
set -euo pipefail

mkdir -p /logs/verifier

# Temporarily disable exit on error so pytest failures don't abort the script
set +e
pytest \
  --ctrf /logs/verifier/ctrf.json \
  /tests/test_outputs.py \
  -rA
EXIT_CODE=$?
set -e

if [ $EXIT_CODE -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi
