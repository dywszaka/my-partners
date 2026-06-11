#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
AGENT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
REPO_ROOT="$(cd "$AGENT_DIR/../.." && pwd)"

"$REPO_ROOT/scripts/build_agents_prompt.sh" \
  "${1:-$AGENT_DIR/AGENTS.md}" \
  "${2:-$AGENT_DIR/templates}" \
  "$REPO_ROOT/capabilities/thinking-coach.md" \
  "$REPO_ROOT/capabilities/template-guided-writing.md" \
  "$REPO_ROOT/capabilities/obsidian-artifact-writing.md"
