#!/usr/bin/env bash
set -e

echo "Open elevator example"

cd "$(dirname "$0")/../.."
exec env PYTHONPATH=src python -m mbse.examples.elevator --open-browser
