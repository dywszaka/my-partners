#!/usr/bin/env bash
set -euo pipefail

AGENTS_FILE="${1:-AGENTS.md}"
TEMPLATES_DIR="${2:-templates}"

if [[ ! -f "$AGENTS_FILE" ]]; then
  echo "error: agents file not found: $AGENTS_FILE" >&2
  exit 1
fi

cat "$AGENTS_FILE"

if [[ ! -d "$TEMPLATES_DIR" ]]; then
  exit 0
fi

template_files=()
while IFS= read -r template_file; do
  template_files+=("$template_file")
done < <(find "$TEMPLATES_DIR" -type f -name '*.md' ! -name '_*.md' | sort)

if [[ "${#template_files[@]}" -eq 0 ]]; then
  exit 0
fi

printf '\n\n## Template Catalog\n\n'
printf 'The following templates were discovered from local template metadata. Use this catalog only to select which template to load progressively when the conversation needs structure.\n\n'

for template_file in "${template_files[@]}"; do
  name="$(awk '
    NR == 1 && $0 == "---" { in_header = 1; next }
    in_header && $0 == "---" { exit }
    in_header && tolower($0) ~ /^name:[[:space:]]*/ {
      sub(/^[Nn][Aa][Mm][Ee]:[[:space:]]*/, "")
      print
      exit
    }
  ' "$template_file")"
  desc="$(awk '
    NR == 1 && $0 == "---" { in_header = 1; next }
    in_header && $0 == "---" { exit }
    in_header && tolower($0) ~ /^desc:[[:space:]]*/ {
      sub(/^[Dd][Ee][Ss][Cc]:[[:space:]]*/, "")
      print
      exit
    }
  ' "$template_file")"

  if [[ -z "$name" || -z "$desc" ]]; then
    echo "warning: skipping template missing name or desc: $template_file" >&2
    continue
  fi

  printf -- '- `%s`\n' "$template_file"
  printf '  - name: %s\n' "$name"
  printf '  - desc: %s\n' "$desc"
done
