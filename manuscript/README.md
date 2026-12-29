# Typesetting

Run XeLaTeX twice from the directory containing article.tex. References are included. Keep the figures directory alongside the TeX files.

    xelatex -no-shell-escape article.tex
    xelatex -no-shell-escape article.tex

The layout uses Times New Roman and Arial where available, with TeX Gyre Termes and TeX Gyre Heros as fallbacks. Using other fonts can change line and page breaks. The article PDF is the reference rendering.

## AI disclosure

OpenAI Codex assisted with study design, literature review, programming, data analysis, figure preparation, interpretation and manuscript drafting and revision.

## Supporting materials

The ZIP includes a Python check of selected results from the figure tables. The full data-processing workflow is outside this package.

From the manuscript directory, run python check.py with Python 3 to verify selected results. The script reads only the supplied files.
