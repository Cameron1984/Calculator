#!/bin/bash
# stop script if any command fails
set -e

echo "=== Docker smoke check ==="

# run docker image
docker run --rm -v "$PWD/smoke:/smoke" calculator:ci python batch_runner.py /smoke/smoke-input.csv /smoke/actual.csv

echo "Comparing actual output with expected output..."

# compare expected vs actual
# if they differ, diff returns non-0 value
diff -u --strip-trailing-cr smoke/smoke-output.csv smoke/actual.csv

echo "DOCKER SMOKE CHECK PASSED"