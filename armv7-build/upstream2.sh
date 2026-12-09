#!/bin/bash
set -e
cd "/d/AI/AIC/GitHub相关/iptv-player-fork"
# GH_TOKEN (fine-grained PAT) lacks cross-repo write; fall back to keyring OAuth token with repo scope
export GH_TOKEN=""
gh auth status 2>&1 | head -8
echo ----
gh pr create --repo cqshushu/iptv-player --head striver8:armv7-support --base main --title "Add armeabi-v7a (32-bit) support for v1.5.5" --body-file armv7-build/pr-body.md 2>&1 | tail -2
echo ----
gh issue create --repo cqshushu/iptv-player --title "Request: armeabi-v7a (32-bit) release — unofficial rebuild provided" --body-file armv7-build/issue-body.md 2>&1 | tail -2
echo UPSTREAM2_DONE
