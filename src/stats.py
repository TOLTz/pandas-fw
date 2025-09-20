from __future__ import annotations
import numpy as np
import pandas as pd

# Estatísticas compartilhadas e específicas de cada bloco de gráficos

def base_descriptives(df: pd.DataFrame) -> pd.DataFrame:
    desc_words = df["body_len_words"].describe().rename(lambda x: f"words_{x}")
    desc_chars = df["body_len_chars"].describe().rename(lambda x: f"chars_{x}")
    out = pd.concat([desc_words, desc_chars]).reset_index()
    out.columns = ["metric", "value"]
    return out


def top10_posts_by_comments(df: pd.DataFrame) -> pd.DataFrame:
    counts = df.groupby("postId", as_index=False).size().rename(columns={"size": "comments_count"})
    return counts.sort_values("comments_count", ascending=False).head(10).reset_index(drop=True)


def top10_email_domains(df: pd.DataFrame) -> pd.DataFrame:
    dom = df["email_domain"].value_counts().reset_index()
    dom.columns = ["email_domain", "count"]
    return dom.head(10)


def histogram_words(df: pd.DataFrame, bins: int = 20) -> pd.DataFrame:
    counts, edges = np.histogram(df["body_len_words"], bins=bins)
    return pd.DataFrame({
        "bin_left": edges[:-1],
        "bin_right": edges[1:],
        "count": counts,
    })