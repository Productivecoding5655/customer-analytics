#!/bin/bash

# Define the container name
CONTAINER_NAME=${1:-bigdata_container}

echo "Copying outputs from container: $CONTAINER_NAME"
mkdir -p results/

# Copy CSV files
docker cp ${CONTAINER_NAME}:/app/pipeline/data_raw.csv results/ 2>/dev/null || echo "data_raw.csv not found"
docker cp ${CONTAINER_NAME}:/app/pipeline/data_preprocessed.csv results/ 2>/dev/null || echo "data_preprocessed.csv not found"

# Copy Text files
docker cp ${CONTAINER_NAME}:/app/pipeline/insight1.txt results/ 2>/dev/null || echo "insight1.txt not found"
docker cp ${CONTAINER_NAME}:/app/pipeline/insight2.txt results/ 2>/dev/null || echo "insight2.txt not found"
docker cp ${CONTAINER_NAME}:/app/pipeline/insight3.txt results/ 2>/dev/null || echo "insight3.txt not found"
docker cp ${CONTAINER_NAME}:/app/pipeline/clusters.txt results/ 2>/dev/null || echo "clusters.txt not found"

# Copy PNG file
docker cp ${CONTAINER_NAME}:/app/pipeline/summary_plot.png results/ 2>/dev/null || echo "summary_plot.png not found"

echo "All available outputs have been copied to results/"

# Stop and remove the container
echo "Stopping container $CONTAINER_NAME..."
docker stop ${CONTAINER_NAME}

echo "Removing container $CONTAINER_NAME..."
docker rm ${CONTAINER_NAME}

echo "Done."
