#!/usr/bin/env bash
# Appendix G. Fixing Ollama Image Generation Errors — Homebrew v0.32.5 reinstall script
#
# Ollama temporarily removed image generation starting with v0.32.6. To work around the problem
# this causes, install v0.32.5 (the last version that supports image generation) with Homebrew
# and block automatic upgrades.
#
# Usage:
#   bash install_ollama_0325.sh
set -e

echo "1/3 Stopping and removing the existing Ollama service..."
brew services stop ollama 2>/dev/null || true
brew uninstall ollama 2>/dev/null || true

echo "2/3 Installing Ollama v0.32.5..."
brew install https://raw.githubusercontent.com/Homebrew/homebrew-core/8951566dc5fa72925e694c67bbe55bf4e527bb9d/Formula/o/ollama.rb

echo "3/3 Preventing an automatic upgrade to the latest version (brew pin)..."
brew pin ollama

brew services start ollama

echo "Done. Run 'ollama --version' to confirm the version is 0.32.5."
