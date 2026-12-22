#!/bin/sh
set -eu
root=$(CDPATH='' cd -P "$(dirname "$0")" && pwd)
if ! command -v code >/dev/null 2>&1; then
  echo "VS Code CLI not found. Add code to PATH and reopen the terminal." >&2
  exit 1
fi
if [ ! -f "$root/main.tex" ]; then
  echo "Keep this launcher next to main.tex." >&2
  exit 1
fi
installed=$(code --list-extensions)
if ! printf '%s\n' "$installed" | grep -Fixq 'james-yu.latex-workshop'; then
  code --install-extension james-yu.latex-workshop
fi
exec code --new-window "$root" "$root/main.tex"
