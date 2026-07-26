#!/usr/bin/env bash
set -e

echo "Installing agentic-coding-workbench CLI..."
npm install -g ./

echo "Initializing workspace..."
agentbench init

echo "Done. Edit .env, then run: agentbench doctor"
