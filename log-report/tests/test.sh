#!/bin/bash
# pytest and pytest-json-ctrf are baked into environment/Dockerfile, so this
# script installs nothing at verify time (no uvx / pip / curl).

mkdir -p /logs/verifier

# CTRF produces a standard JSON test report at /logs/verifier/ctrf.json.
pytest --ctrf /logs/verifier/ctrf.json /tests/test_outputs.py -rA
rc=$?

if [ "$rc" -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
else
  echo 0 > /logs/verifier/reward.txt
fi

exit 0
