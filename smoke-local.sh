#!/bin/bash

# Stop the script if any command fails
set -e

echo "=== Local Docker smoke check ==="

# Give the temporary container a name
container_name="calculator-smoke"

# Create a container from our Docker image
docker create --name "$container_name" calculator:ci \
    python batch_runner.py /tmp/smoke-input.csv /tmp/actual.csv

# Copy the input CSV from our Mac into the container
docker cp smoke/smoke-input.csv "$container_name":/tmp/smoke-input.csv

# Start the container and wait for it to finish
docker start -a "$container_name"

# Copy the generated CSV from the container to our Mac
docker cp "$container_name":/tmp/actual.csv smoke/actual.csv

# Remove the temporary container
docker rm "$container_name"

# Compare the actual output against the expected output
diff -u --strip-trailing-cr smoke/smoke-output.csv smoke/actual.csv

echo "LOCAL DOCKER SMOKE CHECK PASSED"