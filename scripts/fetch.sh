#!/bin/sh
# Download the Arms Control Association's "The Nuclear Testing Tally" page into archive/ (not committed).
set -eu
cd "$(dirname "$0")/.."
curl -sSfL -A "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)" -o archive/aca-tally.html https://www.armscontrol.org/factsheets/nuclear-testing-tally
shasum -a 256 archive/aca-tally.html > archive/SHA256SUMS
