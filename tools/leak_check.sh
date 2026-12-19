#!/usr/bin/env bash
# Prueft, ob persoenliche Daten in den Dateien stecken, die ins Repo gehen.
#
# Aufruf:  tools/leak_check.sh <denylist.txt>
#
# Die Denylist ist eine Textdatei mit einem Begriff pro Zeile (Name, Mail, Telefon, LinkedIn-Handle,
# Arbeitgeber, Hochschule, Firmen, bei denen du dich beworben hast, Notion-IDs ...). Zeilen mit # werden
# ignoriert. Treffer zaehlen nur als ganzes Wort (sonst schlaegt "Arm" in "Farm" an). Die Denylist selbst NIE ins Repo legen, sie ist genau die Liste, die geschuetzt werden soll.
#
# Geprueft werden nur Dateien, die git committen wuerde (getrackt oder neu und nicht ignoriert),
# und zusaetzlich alle Commit-Autoren. Exit-Code 1 bei Treffern.
set -euo pipefail

liste="${1:-}"
if [[ -z "$liste" || ! -f "$liste" ]]; then
  echo "Aufruf: $0 <denylist.txt>"
  exit 2
fi

cd "$(git rev-parse --show-toplevel)"
muster=$(mktemp)
trap 'rm -f "$muster"' EXIT
grep -v '^\s*#' "$liste" | sed '/^\s*$/d' > "$muster"

treffer=0
while IFS= read -r -d '' f; do
  if out=$(grep -niwF -f "$muster" -- "$f"); then
    echo "== $f"
    echo "$out" | head -20
    treffer=1
  fi
done < <(git ls-files -z --cached --others --exclude-standard)

if git rev-parse HEAD >/dev/null 2>&1; then
  if out=$(git log --format='%an <%ae> / %cn <%ce>' | sort -u | grep -iwF -f "$muster"); then
    echo "== Commit-Autoren"
    echo "$out"
    treffer=1
  fi
fi

if [[ $treffer -eq 0 ]]; then
  echo "Keine Treffer aus $(wc -l < "$muster" | tr -d ' ') Begriffen."
else
  echo
  echo "Treffer gefunden. Vor dem Teilen entfernen."
  exit 1
fi
