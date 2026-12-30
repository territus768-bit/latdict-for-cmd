#!/bin/bash

set -e

mkdir -p "$HOME/.local/bin"

curl -L https://github.com/territus768-bit/latdict-for-cmd/releases/download/v0.1.0/latdict-for-cmd.tar.gz \
    -o "$HOME/.local/bin/"

tar -xzvf latdict-for-cmd.tar.gz
rm latdict-for-cmd.tar.gz

chmod +x "$HOME/.local/bin/latdict-for-cmd/dist/lookup/lookup"

echo "Installation complete!"
echo "Run: latin-dictionary"
