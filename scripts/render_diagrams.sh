#!/usr/bin/env bash
# Render all Mermaid diagram sources in docs/diagrams/ to PNG in docs/images/.
# Requires: npx (Node.js). Uses @mermaid-js/mermaid-cli. Free and offline-capable
# after the first package download.
set -euo pipefail
cd "$(dirname "$0")/.."
for src in docs/diagrams/*.mmd; do
  name="$(basename "$src" .mmd)"
  npx -y @mermaid-js/mermaid-cli -i "$src" -o "docs/images/${name}.png" -b white -s 2
  echo "rendered: docs/images/${name}.png"
done
