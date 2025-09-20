from __future__ import annotations
import argparse
from pathlib import Path
from datetime import datetime
import pandas as pd


if __name__ == "__main__" and __package__ is None:
    import sys, pathlib
    sys.path.append(str(pathlib.Path(__file__).resolve().parent.parent))  # adiciona raiz do projeto

try:
    from src.config import RAW_DIR, INTERMEDIATE_DIR, CSV_DIR, LOGS_DIR
    from src.io_utils import ensure_dirs, save_json, save_csv
    from src.data_fetcher import fetch_comments, FetchError
    from src.processing import enrich_comments
    from src.viz_pyplot import render_pyplot
    from src.viz_matplotlib import render_matplotlib
    from src.timing import stopwatch
except ImportError:  # fallback se rodar dentro de src/
    from config import RAW_DIR, INTERMEDIATE_DIR, CSV_DIR, LOGS_DIR
    from io_utils import ensure_dirs, save_json, save_csv
    from data_fetcher import fetch_comments, FetchError
    from processing import enrich_comments
    from viz_pyplot import render_pyplot
    from viz_matplotlib import render_matplotlib
    from timing import stopwatch

def latest_enriched_csv() -> Path | None:
    if not INTERMEDIATE_DIR.exists():
        return None
    files = sorted(INTERMEDIATE_DIR.glob("comments_enriched_*.csv"))
    return files[-1] if files else None


def run_part1() -> Path:
    """Coleta 500 comentários, salva bruto (json/csv) e enriquecido. Retorna o caminho do CSV enriquecido."""
    ensure_dirs(RAW_DIR, INTERMEDIATE_DIR)

    print("[Parte 1] Baixando comentários...")
    df_raw = fetch_comments()

    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    raw_json = RAW_DIR / f"comments_{ts}.json"
    raw_csv = RAW_DIR / f"comments_{ts}.csv"
    save_json(df_raw.to_dict(orient="records"), raw_json)
    save_csv(df_raw, raw_csv)

    print("[Parte 1] Enriquecendo DataFrame...")
    df_enriched = enrich_comments(df_raw)
    inter_csv = INTERMEDIATE_DIR / f"comments_enriched_{ts}.csv"
    save_csv(df_enriched, inter_csv)

    print("[Parte 1] Concluído.")
    print(f"  RAW JSON: {raw_json}")
    print(f"  RAW CSV:  {raw_csv}")
    print(f"  ENRICHED: {inter_csv}")
    return inter_csv

def run_part2(input_csv: Path | None = None) -> dict:
    """Gera estatísticas e gráficos para pyplot e OO, grava CSVs e loga tempos.
    Retorna dict com caminhos gerados.
    """
    ensure_dirs(CSV_DIR, LOGS_DIR)

    if input_csv is None:
        input_csv = latest_enriched_csv()
    if input_csv is None or not Path(input_csv).exists():
        raise FileNotFoundError("CSV enriquecido não encontrado. Rode a Parte 1 primeiro, ou use --input.")

    print(f"[Parte 2] Lendo: {input_csv}")
    df = pd.read_csv(input_csv)

    # Tempo matplotlib.pyplot
    with stopwatch() as elapsed_py:
        out_py = render_pyplot(df)
    t_py = elapsed_py()

    # Tempo Matplotlib OO
    with stopwatch() as elapsed_oo:
        out_oo = render_matplotlib(df)
    t_oo = elapsed_oo()

    # Salvar CSVs
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    csv_py = CSV_DIR / f"estatisticas_pyplot_{ts}.csv"
    csv_oo = CSV_DIR / f"estatisticas_matplotlib_{ts}.csv"

    df_py = pd.concat([
        out_py["stats"]["top10_posts"].assign(_section="top10_posts_pyplot"),
        out_py["stats"]["hist_words"].assign(_section="hist_words_pyplot"),
    ], ignore_index=True)
    save_csv(df_py, csv_py)

    df_oo = pd.concat([
        out_oo["stats"]["top10_domains"].assign(_section="top10_email_domains_matplotlib"),
        out_oo["stats"]["descriptives"].assign(_section="boxplot_summary_matplotlib"),
    ], ignore_index=True)
    save_csv(df_oo, csv_oo)

    # Log tempos
    log_path = LOGS_DIR / "execucao_unificado.txt"
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(f"\n[{ts}] tempo_pyplot={t_py:.6f}s tempo_matplotlib_oo={t_oo:.6f}s")

    print("[Parte 2] Concluído.")
    print(f"  CSV (pyplot):      {csv_py}")
    print(f"  CSV (matplotlib):  {csv_oo}")
    print(f"  Log tempos:        {log_path}")

    return {
        "csv_py": str(csv_py),
        "csv_oo": str(csv_oo),
        "log": str(log_path),
        "fig_py_top10": out_py["paths"]["top10_posts"],
        "fig_py_hist": out_py["paths"]["hist_words"],
        "fig_oo_domains": out_oo["paths"]["top10_domains"],
        "fig_oo_box": out_oo["paths"]["boxplot"],
    }


# ---------------------------
# CLI
# ---------------------------

def main() -> None:
    parser = argparse.ArgumentParser(description="Main Roda os 2")
    parser.add_argument(
        "--mode",
        choices=["all", "part1", "part2"],
        default="all",
        help="Escolha o que executar (padrão: all)",
    )
    parser.add_argument(
        "--input",
        type=str,
        default=None,
        help="CSV enriquecido",
    )
    args = parser.parse_args()

    enriched_path: Path | None = None

    if args.mode in ("all", "part1"):
        try:
            enriched_path = run_part1()
        except FetchError as e:
            print(f"Falha na Parte 1: {e}")
            raise

    if args.mode in ("all", "part2"):
        input_csv = Path(args.input) if args.input else (enriched_path if enriched_path else None)
        run_part2(input_csv)


if __name__ == "__main__":
    main()
