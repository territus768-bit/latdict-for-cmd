#!/bin/bash

set -e

mkdir -p "$HOME/.local/bin"

curl -L https://github.com/territus768-bit/latdict-for-cmd/releases/latest/download/latin-dictionary \
    -o "$HOME/.local/bin/latin-dictionary"

chmod +x "$HOME/.local/bin/latin-dictionary"

echo "Installation complete!"
echo "Run: latin-dictionary"
