from __future__ import annotations
import matplotlib
matplotlib.use("Agg")  # backend não interativo, gera png sem ter q abrir guia
import matplotlib.pyplot as plt
from pathlib import Path
import pandas as pd

from .stats import top10_posts_by_comments, histogram_words
from .config import FIGURES_DIR


def render_pyplot(df: pd.DataFrame) -> dict:
    """Gera gráficos com pyplot e retorna dict com caminhos gerados e dados usados.
    Retorna: {"paths": {...}, "stats": {"top10_posts": df, "hist_words": df}}
    """
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)

    # Top 10 posts por nº de comentários
    top10 = top10_posts_by_comments(df)
    fig1 = plt.figure(figsize=(9, 5))
    plt.bar(top10["postId"].astype(str), top10["comments_count"])  # não definimos cores
    plt.title("Top 10 postId por nº de comentários (pyplot)")
    plt.xlabel("postId")
    plt.ylabel("nº comentários")
    plt.tight_layout()
    path1 = FIGURES_DIR / "pyplot_top10_posts.png"
    fig1.savefig(path1, dpi=140)
    plt.close(fig1)

    # Histograma de nº de palavras
    hist_df = histogram_words(df, bins=20)
    fig2 = plt.figure(figsize=(9, 5))
    plt.hist(df["body_len_words"], bins=20)  # sem cores específicas
    plt.title("Distribuição de tamanho (palavras) - pyplot")
    plt.xlabel("nº de palavras")
    plt.ylabel("frequência")
    plt.tight_layout()
    path2 = FIGURES_DIR / "pyplot_hist_palavras.png"
    fig2.savefig(path2, dpi=140)
    plt.close(fig2)

    return {
        "paths": {"top10_posts": str(path1), "hist_words": str(path2)},
        "stats": {"top10_posts": top10, "hist_words": hist_df},
    }