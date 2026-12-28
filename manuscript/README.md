# Typesetting

Run XeLaTeX twice from the directory containing article.tex. References are included. Keep the figures directory alongside the TeX files.

    xelatex -no-shell-escape article.tex
    xelatex -no-shell-escape article.tex

The layout uses Times New Roman and Arial where available, with TeX Gyre Termes and TeX Gyre Heros as fallbacks. Using other fonts can change line and page breaks. The article PDF is the reference rendering.
