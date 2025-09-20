from __future__ import annotations
import matplotlib
matplotlib.use("Agg")
from matplotlib.backends.backend_agg import FigureCanvasAgg as FigureCanvas
import matplotlib.figure as figure
from pathlib import Path
import pandas as pd

from .stats import top10_email_domains, base_descriptives
from .config import FIGURES_DIR


def render_matplotlib(df: pd.DataFrame) -> dict:
    """Gera gráficos no estilo OO (Figure/Axes) e retorna dict de caminhos e estatísticas."""
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    # Barra: Top 10 domínios de e-mail
    top10_dom = top10_email_domains(df)
    fig = figure.Figure(figsize=(9, 5))
    FigureCanvas(fig)
    ax = fig.add_subplot(111)
    ax.bar(top10_dom["email_domain"], top10_dom["count"])  # sem cor definida
    ax.set_title("Top 10 domínios de e-mail (OO)")
    ax.set_xlabel("domínio")
    ax.set_ylabel("nº comentários")
    fig.tight_layout()
    path1 = FIGURES_DIR / "matplotlib_top10_dominios.png"
    fig.savefig(path1, dpi=140)

    # Boxplot palavras vs. caracteres
    desc = base_descriptives(df)
    fig_b = figure.Figure(figsize=(9, 5))
    FigureCanvas(fig_b)
    ax_b = fig_b.add_subplot(111)
    ax_b.boxplot([df["body_len_words"], df["body_len_chars"]], labels=["palavras", "caracteres"], showmeans=True)
    ax_b.set_title("Boxplot do tamanho dos comentários (OO)")
    ax_b.set_ylabel("tamanho")
    fig_b.tight_layout()
    path2 = FIGURES_DIR / "matplotlib_boxplot_tamanhos.png"
    fig_b.savefig(path2, dpi=140)

    return {
        "paths": {"top10_domains": str(path1), "boxplot": str(path2)},
        "stats": {"top10_domains": top10_dom, "descriptives": desc},
    }