# Pinned to an approved stable python base image digest
FROM python:3.10-slim@sha256:55030992389d4ee7949392c02c611488c0d12e2e7178a5e8f4803960ec7e2467

WORKDIR /workspace

# Install system dependencies securely
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Pre-bake necessary dependencies for both runtime and testing
RUN pip install --no-cache-dir \
    pandas==2.2.2 \
    pytest==8.2.2

COPY . /workspace