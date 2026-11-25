#!/usr/bin/env bash
# Put the Ideas 2 + 3 section into the Overleaf project.
#
#   from anywhere:                 bash /home/eunsukim/mllm_project/idea23/out/paper/push_to_overleaf.sh
#   from inside an existing clone: bash .../push_to_overleaf.sh .
#
# With no argument the script clones the project into a temporary directory; git will then ask for a password,
# which is the Overleaf git token from Account Settings -> Git Integration (the username is already "git").
# Give it "." (or any path) to use a clone you already have, which skips the clone and reuses its credentials.
#
# Only three paths are touched: idea2.tex, figures/idea2/, tables/idea2/.
# Nothing else in the project is read, changed or removed.
set -euo pipefail

REMOTE="https://git@git.overleaf.com/6a9dfcdbf80e851d9b9383f2"
SRC="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET="${1:-}"

if [ -n "$TARGET" ]; then
  WORK="$(cd "$TARGET" && pwd)"
  git -C "$WORK" rev-parse --git-dir >/dev/null 2>&1 || { echo "$WORK is not a git repository" >&2; exit 1; }
  echo "using the clone at $WORK"
  CLEANUP=""
else
  WORK="${TMPDIR:-/tmp}/overleaf-idea2-$$"
  echo "cloning $REMOTE"
  git clone "$REMOTE" "$WORK"
  CLEANUP="$WORK"
fi

mkdir -p "$WORK/figures/idea2" "$WORK/tables/idea2"
cp "$SRC/idea2.tex" "$WORK/idea2.tex"
cp "$SRC/figures/idea2/"*.pdf "$WORK/figures/idea2/"
cp "$SRC/tables/idea2/"*.tex "$WORK/tables/idea2/"

cd "$WORK"
git add idea2.tex figures/idea2 tables/idea2
if git diff --cached --quiet; then
  echo "nothing changed; not committing"
else
  git commit -m "Add Ideas 2+3 section: figures, tables and the float skeleton"
  git push
  echo "pushed"
fi

echo
echo "In the Overleaf project, add to the main document:"
echo "    \\input{idea2.tex}"
echo "and make sure the preamble has graphicx, booktabs and amsmath."
[ -n "$CLEANUP" ] && echo && echo "working copy left at $CLEANUP (delete when done)"
exit 0
