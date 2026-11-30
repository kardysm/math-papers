#!/bin/sh
# Build every paper's PDF with TeX Live in a container (no local TeX needed).
# Each main*.tex in a paper directory is built (main.tex, and translations such as main-pl.tex).
# Usage: ./build.sh            (all papers)
#        ./build.sh 01-...     (one paper directory under papers/)
# Requires podman (or docker) and the image docker.io/texlive/texlive:latest-medium.
# SELinux labelling is disabled for the build container instead of relabelling the paper folders
# (:Z), which would lock other containers that share this repository out of them.
set -e
cd "$(dirname "$0")/papers"
IMG=docker.io/texlive/texlive:latest-medium
RUN=$(command -v podman || command -v docker)
for d in ${1:-*/}; do
  d=${d%/}
  [ -f "$d/main.tex" ] || continue
  echo "== $d"
  "$RUN" run --rm --security-opt label=disable -v "$PWD/$d":/work -w /work "$IMG" sh -c \
    'for f in main*.tex; do b=${f%.tex}; [ "$b" = main ] && L=build.log || L=build-$b.log; for i in 1 2 3; do pdflatex -interaction=nonstopmode -halt-on-error "$f" > "$L" 2>&1 || { tail -30 "$L"; exit 1; }; done; grep -E "undefined|Warning: (Reference|Citation)" "$b.log" || true; done'
  rm -f "$d"/main*.aux "$d"/main*.out "$d"/main*.toc
done
