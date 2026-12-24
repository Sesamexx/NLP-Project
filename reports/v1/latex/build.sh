#!/bin/bash
set -eu
pdflatex -interaction=nonstopmode -halt-on-error main.tex > first.txt || { tail -22 first.txt; exit 1; }
if command -v bibtex >/dev/null; then bibtex main; else bibtex.original main; fi
pdflatex -interaction=nonstopmode -halt-on-error main.tex > second.txt || { tail -22 second.txt; exit 1; }
pdflatex -interaction=nonstopmode -halt-on-error main.tex > last.txt || { tail -22 last.txt; exit 1; }
grep -E 'Overfull|LaTeX Warning|Package .*Warning|Output written' last.txt || true
