#!/bin/bash

set -e

mkdir -p "$HOME/.local/bin"

curl -fL https://github.com/territus768-bit/latdict-for-cmd/releases/download/v0.1.0/latdict-for-cmd.tar.gz \
    -o "$HOME/.local/bin/latdict-for-cmd.tar.gz"

tar -xzvf "$HOME/.local/bin/latdict-for-cmd.tar.gz" -C "$HOME/.local/bin"
rm "$HOME/.local/bin/latdict-for-cmd.tar.gz"

chmod +x "$HOME/.local/bin/latdict-for-cmd/dist/lookup/lookup"

ln -s "$HOME/.local/bin/latdict-for-cmd/dist/lookup/lookup" "$HOME/.local/bin/lookup"

echo "Installation complete!"
echo "Run: lookup"
