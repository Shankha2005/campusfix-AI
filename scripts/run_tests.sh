#!/usr/bin/env bash

set -e

echo "Running backend tests..."
cd backend
pytest
cd ..

echo "Running ML tests..."
pytest ml/tests

echo "Running frontend tests..."
cd frontend
npm install
npm test