from pathlib import Path


# API
BASE_URL = "https://jsonplaceholder.typicode.com/comments"


# Diretórios de onde vão ficar os arquivos
ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "output"
RAW_DIR = OUTPUT_DIR / "raw"
INTERMEDIATE_DIR = OUTPUT_DIR / "intermediate"
FIGURES_DIR = OUTPUT_DIR / "figures"
CSV_DIR = OUTPUT_DIR / "csv"
LOGS_DIR = OUTPUT_DIR / "logs"


# Quantos itens vou pegar
EXPECTED_ROWS = 500