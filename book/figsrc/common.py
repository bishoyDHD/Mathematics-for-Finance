"""Shared settings for all figures of the book edition.

Every figure is written as a vector PDF. Text and formulas are set by LuaLaTeX
with the same fonts as the book (matplotlib's pgf backend).
"""
import os
import shutil
import subprocess
import matplotlib
matplotlib.use("pgf")
import matplotlib.pyplot as plt
import matplotlib.ticker
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "figures")

NAVY, BRICK, FOREST, OCHRE, SLATE = "#1B365D", "#A23B2A", "#2E6B4F", "#B7791F", "#5B6770"
SKY = "#6F93BD"

PREAMBLE = r"""
\usepackage{amsmath}
\usepackage[no-math]{fontspec}
\usepackage{libertinust1math}
\usepackage{amssymb}
\usepackage{bm}
\setmainfont{LibertinusSerif}[Extension=.otf,UprightFont=*-Regular,ItalicFont=*-Italic,BoldFont=*-Bold,BoldItalicFont=*-BoldItalic,Numbers=Lining]
\setsansfont{LibertinusSans}[Extension=.otf,UprightFont=*-Regular,ItalicFont=*-Italic,BoldFont=*-Bold,Numbers=Lining]
"""
plt.rcParams.update({
    "pgf.texsystem": "lualatex",
    "pgf.rcfonts": False,
    "pgf.preamble": PREAMBLE,
    "text.usetex": True,
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.5,
    "axes.edgecolor": SLATE,
    "axes.linewidth": 0.7,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": "#D9DEE3",
    "grid.linewidth": 0.5,
    "axes.axisbelow": True,
    "xtick.color": SLATE, "ytick.color": SLATE,
    "xtick.labelcolor": "black", "ytick.labelcolor": "black",
    "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "legend.frameon": False,
    "lines.linewidth": 1.6,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.03,
})
TEXTWIDTH = 150 / 25.4        # width of the text block in inches

def fig(w=1.0, h=0.5, **kw):
    """Figure whose width is w text widths and whose height is h text widths."""
    return plt.subplots(figsize=(TEXTWIDTH * w, TEXTWIDTH * h), **kw)

def pct(ax, which="both", dec=0):
    f = matplotlib.ticker.FuncFormatter(lambda v, _: rf"{100*v:.{dec}f}\%".replace("-", "$-$"))
    if which in ("both", "x"): ax.xaxis.set_major_formatter(f)
    if which in ("both", "y"): ax.yaxis.set_major_formatter(f)

def steps(ax, x=None, y=None):
    """Distance between the ticks, so that rounded tick labels are exact."""
    if x: ax.xaxis.set_major_locator(matplotlib.ticker.MultipleLocator(x))
    if y: ax.yaxis.set_major_locator(matplotlib.ticker.MultipleLocator(y))

def compact(path):
    """Rewrite the file with Ghostscript, if it is installed: the same vector
    picture with the same embedded fonts, but about a tenth of the size."""
    gs = shutil.which("gs")
    if gs is None:
        return
    subprocess.run([gs, "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER", "-sDEVICE=pdfwrite",
                    "-dCompatibilityLevel=1.5", "-dEmbedAllFonts=true", "-dSubsetFonts=true",
                    "-dCompressFonts=true", "-dAutoRotatePages=/None",
                    "-dColorConversionStrategy=/LeaveColorUnchanged",
                    "-sOutputFile=" + path + ".new", path], check=True)
    os.replace(path + ".new", path)

def save(f, name):
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, name + ".pdf")
    f.savefig(path, metadata={"Creator": None, "Producer": None, "CreationDate": None})
    compact(path)
    plt.close(f)
    print("wrote", name + ".pdf")
