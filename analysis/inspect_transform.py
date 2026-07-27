"""
Sanity check manual das funcoes de etl/transform.py: carrega um JSON de
data/raw/ e imprime o shape dos DataFrames gerados.

Uso: python analysis/inspect_transform.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from etl.transform import animes_to_dataframe, extract_genres, extract_studios

raw_file = sorted((ROOT / "data" / "raw").glob("top_anime*.json"))[0]
raw_records = json.loads(raw_file.read_text(encoding="utf-8"))["data"]

animes_df = animes_to_dataframe(raw_records)
genres_df, anime_genres_df = extract_genres(raw_records)
studios_df, anime_studios_df = extract_studios(raw_records)

print(f"arquivo: {raw_file.name}")
print(f"animes: {animes_df.shape}")
print(f"genres: {genres_df.shape}")
print(f"anime_genres: {anime_genres_df.shape}")
print(f"studios: {studios_df.shape}")
print(f"anime_studios: {anime_studios_df.shape}")
