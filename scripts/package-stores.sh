#!/bin/sh
# Build a store zip with manifest.json at the root of the archive.
#
# Usage:
#   ./scripts/package-stores.sh            # both zips
#   ./scripts/package-stores.sh chrome     # dist/lichess-gmail-chrome.zip
#   ./scripts/package-stores.sh firefox    # dist/lichess-gmail-firefox.zip
set -eu
cd "$(dirname "$0")/.."
exec python3 scripts/package_stores.py "$@"
