#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
pdflatex -interaction=nonstopmode -halt-on-error praca_PL_nowe.tex
bibtex praca_PL_nowe
pdflatex -interaction=nonstopmode -halt-on-error praca_PL_nowe.tex
pdflatex -interaction=nonstopmode -halt-on-error praca_PL_nowe.tex
