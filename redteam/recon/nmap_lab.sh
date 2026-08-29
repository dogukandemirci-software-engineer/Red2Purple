#!/usr/bin/env bash
set -euo pipefail
TARGET="${1:-127.0.0.1}"
case "$TARGET" in
  127.0.0.1|localhost|::1) ;;
  *) echo "Refusing non-loopback target. Use an explicitly authorized lab host and adapt this script manually." >&2; exit 1;;
esac
nmap -Pn -sV --version-light -p 8000 --script=banner "$TARGET"
