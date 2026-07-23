#!/usr/bin/env bash
set -euo pipefail
install_qoder=0
install_graphify=0
install_pnpm=0
case "${1:-}" in
  --qoder) install_qoder=1 ;;
  --graphify) install_graphify=1 ;;
  --pnpm) install_pnpm=1 ;;
  --all) install_qoder=1; install_graphify=1; install_pnpm=1 ;;
  *) echo "Usage: $0 --qoder|--graphify|--pnpm|--all"; exit 2 ;;
esac
if (( install_qoder )); then
  if ! command -v qodercli >/dev/null 2>&1; then
    npm install -g @qoder-ai/qodercli
  fi
  qodercli --version
fi
if (( install_graphify )); then
  if ! command -v graphify >/dev/null 2>&1; then
    uv tool install graphifyy
  fi
  graphify --version
fi
if (( install_pnpm )); then
  if ! command -v pnpm >/dev/null 2>&1; then
    corepack enable
    corepack prepare pnpm@latest --activate
  fi
  pnpm --version
fi
