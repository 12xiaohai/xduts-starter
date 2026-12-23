#!/bin/sh
set -eu
install=0; editor=1; open=0; project=''; degree=''; mode=basic; collection=//XDUTS; browser=1
while [ "$#" -gt 0 ]; do
  case "$1" in
    --install) install=1 ;;
    --mode) shift; mode=${1:?missing mode} ;;
    --collection) shift; collection=${1:?missing collection} ;;
    --no-browser) browser=0 ;;
    --no-editor) editor=0 ;;
    --open) open=1 ;;
    --degree) shift; degree=${1:?missing degree} ;;
    --project) shift; project=${1:?missing project directory} ;;
    *) echo "Usage: sh setup.sh [--install] [--no-editor] [--project NEW_DIR] [--degree PROFILE] [--mode basic|full] [--collection //NAME] [--no-browser] [--open]" >&2; exit 2 ;;
  esac
  shift
done
die() { echo "$*" >&2; exit 1; }
has() { command -v "$1" >/dev/null 2>&1; }
admin() { if [ "$(id -u)" = 0 ]; then "$@"; else sudo "$@"; fi; }
case "$mode" in
  basic) [ "$browser" = 1 ] || die '--no-browser requires --mode full.' ;;
  full) [ -n "$project" ] || die 'Full mode requires --project. For existing projects use scripts/research.py.' ;;
  *) die 'Expected --mode basic or --mode full.' ;;
esac
case "$degree" in
  '') degree=professional-master ;;
  undergraduate|professional-master|academic-master|academic-doctor|professional-doctor) [ -n "$project" ] || die '--degree needs --project.' ;;
  *) die 'Unknown degree profile.' ;;
esac
thesis_class=xdupgthesis.cls
if [ "$degree" = undergraduate ]; then thesis_class=xduugthesis.cls; fi
if [ "$open" = 1 ]; then
  [ "$editor" = 1 ] && [ -n "$project" ] || die '--open requires --project and an editor.'
fi
case "$project" in [A-Za-z]:/*) if has cygpath; then project=$(cygpath -u "$project"); fi ;; esac
case "$project" in ''|/*) ;; *) project="$PWD/$project" ;; esac
[ ! -e "$project" ] && [ ! -L "$project" ] || die 'Choose a new project directory.'
base=$(CDPATH='' cd -P "$(dirname "$0")/.." && pwd)
cd "$base/scripts"
os=$(uname -s)
PATH="$PATH:/Library/TeX/texbin:/opt/homebrew/bin:/usr/local/bin:/Applications/Visual Studio Code.app/Contents/Resources/app/bin:/snap/bin"
for bin in /usr/local/texlive/20??/bin/*; do
  if [ -x "$bin/xelatex" ]; then PATH="$PATH:$bin"; fi
done
export PATH
missing_tex() {
  for app in latexmk xelatex bibtex kpsewhich; do has "$app" || echo "$app"; done
  if has kpsewhich; then
    for file in "$thesis_class" xdufont.sty gbt7714.sty gbt7714-numerical.bst FandolSong-Regular.otf texgyretermes-regular.otf; do
      kpsewhich "$file" >/dev/null || echo "$file"
    done
  fi
}
missing=$(missing_tex)
if [ "$install" = 1 ] && [ -n "$missing" ]; then
  if [ "$missing" = FandolSong-Regular.otf ]; then
    echo 'Only Fandol is missing.'
  elif has tlmgr && tlmgr --version | grep -q '/usr/local/texlive/'; then
    admin tlmgr install xetex latexmk bibtex xduts gbt7714 tex-gyre ctex
  elif [ "$os" = Darwin ]; then
    if has kpsewhich || has xelatex; then die 'Repair the existing TeX distribution first.'; fi
    has brew || die 'Install Homebrew or MacTeX first.'
    brew install --cask mactex-no-gui
  elif [ "$os" = Linux ] && has apt-get; then
    if has kpsewhich && [ "$(command -v kpsewhich)" != /usr/bin/kpsewhich ]; then
      die 'Use the package manager of the current TeX distribution.'
    fi
    admin apt-get update
    admin apt-get install texlive-xetex texlive-lang-chinese texlive-latex-extra texlive-fonts-recommended texlive-bibtex-extra latexmk
  else
    die "Install TeX Live manually on $os. Missing: $missing"
  fi
  if has kpsewhich && ! kpsewhich FandolSong-Regular.otf >/dev/null; then
    tree=$(kpsewhich -var-value=TEXMFHOME)
    if has cygpath; then tree=$(cygpath -u "$tree"); fi
    case "$tree" in *:*|*';'*) die 'Check TEXMFHOME.' ;; /*) ;; *) die 'Check TEXMFHOME.' ;; esac
    dest="$tree/fonts/opentype/xduts-fandol"
    echo "Adding missing Fandol fonts to $dest"
    fonts=$(mktemp -d)
    curl -fsSL https://mirrors.ctan.org/obsolete/fonts/fandol.zip -o "$fonts/fandol.zip"
    if has sha256sum; then sum=$(sha256sum "$fonts/fandol.zip"); else sum=$(shasum -a 256 "$fonts/fandol.zip"); fi
    [ "${sum%% *}" = 9dedbe62c740eb9c8234c601ab9537907d81044a7942bbfb1626b089bec83839 ] || die 'Fandol checksum mismatch.'
    unzip -q "$fonts/fandol.zip" -d "$fonts"
    mkdir -p "$dest"
    for font in "$fonts"/fandol/*.otf; do
      if ! kpsewhich "$(basename "$font")" >/dev/null; then cp -n "$font" "$dest/"; fi
    done
  fi
  missing=$(missing_tex)
fi
if [ "$editor" = 1 ]; then
  if ! has code && [ "$install" = 1 ]; then
    if [ "$os" = Darwin ]; then
      has brew || die 'Install Homebrew or VS Code first.'
      brew install --cask visual-studio-code
    elif [ "$os" = Linux ] && has apt-get; then
      case "$(dpkg --print-architecture)" in
        amd64) arch=x64 ;; arm64) arch=arm64 ;; *) die 'Install VS Code manually for this architecture.' ;;
      esac
      has curl || admin apt-get install curl ca-certificates
      tmp=$(mktemp -d)
      curl -fLsS --proto '=https' --proto-redir '=https' "https://update.code.visualstudio.com/latest/linux-deb-$arch/stable" -o "$tmp/code.deb"
      admin apt-get install "$tmp/code.deb"
    else
      die 'Install VS Code manually or use --no-editor.'
    fi
  fi
  if has code; then
    extensions=$(code --list-extensions)
    if [ "$install" = 1 ] && ! printf '%s\n' "$extensions" | grep -Fixq james-yu.latex-workshop; then
      code --install-extension james-yu.latex-workshop
      extensions=$(code --list-extensions)
    fi
    printf '%s\n' "$extensions" | grep -Fixq james-yu.latex-workshop || missing="$missing LaTeX Workshop"
  else
    missing="$missing VS Code CLI"
  fi
fi
[ -z "$missing" ] || die "Missing: $missing. Use --install or check PATH and package versions."
echo 'Dependency checks passed.'
if [ -n "$project" ]; then
  mkdir "$project"
  cp -R "$base/assets/template/." "$project/"
  cd "$project"
  if [ "$degree" = undergraduate ]; then
    cp -R "$base/assets/undergraduate/." .
  else
    printf '\\input{config/degrees/%s}\n' "$degree" >config/degree.tex
  fi
  latexmk -xelatex -synctex=1 -interaction=nonstopmode -halt-on-error -file-line-error -outdir=build main.tex
  [ -s build/main.pdf ] && [ -s build/main.log ] || die 'PDF or log not generated.'
  if grep -Ei 'undefined (references|citations)|multiply defined|Missing character:' build/main.log; then die 'Review build/main.log.'; fi
  echo "Built $project/build/main.pdf"
  result=0
  if [ "$mode" = full ]; then
    if has cygpath; then
      # Preserve //collection names across Git Bash and native Windows Python.
      set -- "$(cygpath -m "$base/scripts/research.py")" "$(cygpath -m "$project")" --collection "$collection"
      export MSYS2_ARG_CONV_EXCL='//'
    else
      set -- "$base/scripts/research.py" "$project" --collection "$collection"
    fi
    if [ "$install" = 1 ]; then set -- "$@" --install; fi
    if [ "$browser" = 0 ]; then set -- "$@" --no-browser; fi
    if has python3; then python3 "$@" || result=$?
    elif has python; then python "$@" || result=$?
    else echo 'Python 3.9+ required for scripts/research.py.' >&2; result=1; fi
  fi
  if [ "$open" = 1 ]; then code --new-window . main.tex; fi
  [ "$result" = 0 ] || die 'Research setup incomplete. Keep the project and retry missing steps per README.'
fi
