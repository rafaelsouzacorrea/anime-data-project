"""
Recomendador de animes por similaridade de generos (cosseno sobre uma
matriz binaria anime x genero).
"""
import sqlite3
from pathlib import Path

import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

DB_PATH = Path(__file__).resolve().parent.parent / "db" / "anime.db"


def get_similar_animes(mal_id: int, top_n: int = 10) -> pd.DataFrame:
    """Retorna os top_n animes mais similares a mal_id por generos em comum."""
    conn = sqlite3.connect(DB_PATH)
    try:
        anime_genres_df = pd.read_sql("SELECT mal_id, genre_id FROM anime_genres", conn)
        animes_df = pd.read_sql("SELECT mal_id, title, score FROM animes", conn)
    finally:
        conn.close()

    if mal_id not in anime_genres_df["mal_id"].values:
        raise ValueError(f"mal_id {mal_id} nao tem generos cadastrados em anime_genres")

    matrix = (
        anime_genres_df.assign(present=1)
        .pivot_table(index="mal_id", columns="genre_id", values="present", fill_value=0)
    )

    target_vector = matrix.loc[[mal_id]]
    similarities = cosine_similarity(target_vector, matrix)[0]

    similarity_df = pd.DataFrame({"mal_id": matrix.index, "similarity": similarities})
    similarity_df = similarity_df[similarity_df["mal_id"] != mal_id]

    result = (
        similarity_df.merge(animes_df, on="mal_id")
        .sort_values("similarity", ascending=False)
        .head(top_n)
        [["mal_id", "title", "score", "similarity"]]
        .reset_index(drop=True)
    )
    return result
