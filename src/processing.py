from __future__ import annotations
import re
import pandas as pd

def _clean_text(x: str) -> str:
    return (x or "").strip()

def _word_count(txt: str) -> int:
    return len(re.findall(r"\w+", txt or "", flags=re.UNICODE))

def enrich_comments(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["postId"] = pd.to_numeric(out["postId"], errors="coerce").astype("Int64")
    out["id"] = pd.to_numeric(out["id"], errors="coerce").astype("Int64")
    out["name"] = out["name"].map(_clean_text)
    out["email"] = out["email"].map(lambda e: _clean_text(str(e)).lower())
    out["body"] = out["body"].map(_clean_text)
    out["email_domain"] = out["email"].str.split("@").str[-1]
    out["body_len_chars"] = out["body"].str.len().fillna(0).astype(int)
    out["body_len_words"] = out["body"].map(_word_count).astype(int)
    return out
