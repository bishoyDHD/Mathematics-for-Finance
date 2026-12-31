# Mathematics for Finance: book edition

This folder contains a typeset book edition of the open course text *Mathematics for Finance* by Sukrit Mittal.

**[Read the book: Mathematics-for-Finance-manuscript.pdf](Mathematics-for-Finance-manuscript.pdf)** (235 pages, A4)

The book has 14 chapters in three parts, with numbered definitions, theorems, examples, figures and equations, and with the exercises of the lectures. The appendices contain the recap of lectures 1 to 11, the two problem sets, the course project, the list of changes, and the licence.

## Source and licence

- Original text: Sukrit Mittal, <https://github.com/mittalsukrit/Mathematics-for-Finance>, commit `da09cdf84b460769e050cfd9f3f1f9aac30481dc`.
- Licence: MIT, Copyright (c) 2025 Sukrit Mittal. The licence text is in [LICENSE](LICENSE) and in Appendix F of the book.
- The text was adapted. Notes and lists were turned into full sentences, the figures were drawn again, and clear mistakes were corrected. Appendix E lists every change of content with its page.
- The edition was prepared with the help of an AI assistant. The author of the original text has not reviewed it.

## Files

| Path | Content |
|---|---|
| `Mathematics-for-Finance-manuscript.pdf` | the finished book |
| `main.tex`, `preamble.tex` | main file and settings |
| `front/`, `chapters/`, `back/` | the text |
| `references.bib`, `index.ist` | bibliography data and index style |
| `figures/` | the figures as vector graphics |
| `figsrc/` | Python programs that draw the figures |
| `verify/` | Python programs that recompute the numbers in the text |

## Building the PDF

The book needs a TeX distribution with LuaLaTeX, Biber and the Libertinus fonts, for example a full installation of TeX Live. Run this command in this folder; it writes `main.pdf`:

```bash
latexmk -lualatex main.tex
```

The Python programs need NumPy, SciPy and Matplotlib. Drawing the figures also needs LuaLaTeX. To check the numbers of a chapter, or to draw its figures again:

```bash
python3 verify/ch13.py
```

```bash
python3 figsrc/ch13.py
```

`verify/ch06.py` covers Chapters 5 and 6.
