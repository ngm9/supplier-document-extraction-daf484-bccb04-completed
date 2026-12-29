#!/usr/bin/env bash
# Install dependencies and run the extractor on documents/.
set -eo pipefail
BASE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$BASE_DIR"
python3 -m pip install -q -r requirements.txt
python3 extract.py "$@"
