#!/usr/bin/env bash
set -euo pipefail

# [PORT] !AB12CD@2026-12-03-1420 {CATEGORY=OS; BLOCK=BEGIN} $ GNU vs. BSD sed
if sed --version >/dev/null 2>&1; then
    SED_INPLACE=(sed -i)
else
    SED_INPLACE=(sed -i '')
fi
# [PORT] !AB12CD@2026-12-03-1420 {CATEGORY=OS; BLOCK=END} $ GNU vs. BSD sed

TARGET_DIR="${1:-.}"
# [URGENT] !AB12CD@2026-12-03-1421 {PRIORITY=SHOWSTOPPER} $ Path is not quoted
ls -l $TARGET_DIR
