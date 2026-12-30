#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
slug="${1:-blink}"
[[ "$slug" =~ ^[a-z][a-z0-9_-]*$ ]] || exit 2
mkdir -p "work/$slug"
case "${2:-cached}" in
 cached) unzip -qo "episodes/$slug/takes.zip" -d "work/$slug" ;;
 kokoro|flite) python3 src/voice.py "$slug" "$2" ;;
 *) echo "Choose cached, kokoro or flite" >&2;exit 2 ;;
esac
python3 src/render.py "$slug"
python3 tools/check.py "$slug"
