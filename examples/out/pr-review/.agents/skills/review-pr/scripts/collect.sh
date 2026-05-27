#!/usr/bin/env bash
# Collect simple static signals for a PR. Usage: collect.sh <pr-number>
set -euo pipefail
PR="${1:?usage: collect.sh <pr-number>}"
echo "Collecting static signals for PR #${PR}"
gh pr diff "$PR" --name-only | grep -E '\.(py|ts)$' || true
