import glob, os, unicodedata
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent
COLS = ["bcv", "pos", "parse", "text", "word", "norm", "lemma"]

def load_morphgnt(path=ROOT / "data" / "raw" / "sblgnt"):
    path = Path(path)
    arquivos = sorted(path.glob("*-morphgnt.txt"))
    if not arquivos:
        raise FileNotFoundError(
            f"Nenhum *-morphgnt.txt em {path}. Rode: bash data/raw/download.sh"
        )
    frames = []
    for f in arquivos:
        book = f.name.split("-")[1]
        df = pd.read_csv(f, sep=" ", names=COLS, dtype=str, quoting=3)
        df["book"] = book
        df["chapter"] = df["bcv"].str[2:4].astype(int)
        df["verse"] = df["bcv"].str[4:6].astype(int)
        frames.append(df)
    nt = pd.concat(frames, ignore_index=True)
    for c in ["word", "norm", "lemma"]:
        nt[c] = nt[c].map(lambda s: unicodedata.normalize("NFC", s))
    return nt

def strip_accents(s):
    """Remove acentos e espíritos: λόγος -> λογος"""
    d = unicodedata.normalize("NFD", s)
    return unicodedata.normalize("NFC", "".join(c for c in d if not unicodedata.combining(c)))