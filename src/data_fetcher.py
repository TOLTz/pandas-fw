from __future__ import annotations
import requests
import pandas as pd

try:
    from .config import BASE_URL, EXPECTED_ROWS
except ImportError:
    from config import BASE_URL, EXPECTED_ROWS

class FetchError(RuntimeError):
    pass

def fetch_comments(timeout: int = 30) -> pd.DataFrame:
    try:
        resp = requests.get(BASE_URL, timeout=timeout)
    except requests.RequestException as exc:
        raise FetchError(f"Erro de rede: {exc}") from exc

    if resp.status_code != 200:
        raise FetchError(f"HTTP {resp.status_code} ao acessar {BASE_URL}")

    data = resp.json()
    if not isinstance(data, list):
        raise FetchError("Formato inválido: response não é lista")

    df = pd.DataFrame(data)
    if len(df) != EXPECTED_ROWS:
        raise FetchError(f"Esperava {EXPECTED_ROWS} linhas; recebi {len(df)}")

    return df
