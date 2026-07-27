"""
Carrega os DataFrames transformados no banco SQLite (ver db/schema.sql).
"""
import json
import sqlite3
from pathlib import Path

from transform import animes_to_dataframe, extract_genres, extract_studios

DB_PATH = Path(__file__).resolve().parent.parent / "db" / "anime.db"
SCHEMA_PATH = Path(__file__).resolve().parent.parent / "db" / "schema.sql"
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"


def init_db() -> sqlite3.Connection:
    """Cria o banco (se nao existir) e aplica o schema."""
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
    return conn


def load_animes(conn: sqlite3.Connection, animes_df) -> None:
    # to_sql(replace) derruba/recria a tabela com os dtypes do DataFrame:
    # perde PRIMARY KEY, NOT NULL de title e a coluna updated_at do schema.
    # Aceito aqui pois foi pedido explicitamente; por isso genres/studios
    # usam INSERT OR IGNORE em vez deste padrao.
    animes_df.to_sql("animes", conn, if_exists="replace", index=False)


def load_genres(conn: sqlite3.Connection, genres_df, anime_genres_df) -> None:
    conn.executemany(
        "INSERT OR IGNORE INTO genres (genre_id, name) VALUES (?, ?)",
        genres_df.itertuples(index=False, name=None),
    )
    conn.executemany(
        "INSERT OR IGNORE INTO anime_genres (mal_id, genre_id) VALUES (?, ?)",
        anime_genres_df.itertuples(index=False, name=None),
    )
    conn.commit()


def load_studios(conn: sqlite3.Connection, studios_df, anime_studios_df) -> None:
    conn.executemany(
        "INSERT OR IGNORE INTO studios (studio_id, name) VALUES (?, ?)",
        studios_df.itertuples(index=False, name=None),
    )
    conn.executemany(
        "INSERT OR IGNORE INTO anime_studios (mal_id, studio_id) VALUES (?, ?)",
        anime_studios_df.itertuples(index=False, name=None),
    )
    conn.commit()


def load_from_raw_dir(raw_dir: Path = RAW_DIR) -> None:
    """Le todos os JSON de raw_dir, transforma e recarrega db/anime.db do zero."""
    raw_files = sorted(raw_dir.glob("*.json"))
    raw_records = []
    for raw_file in raw_files:
        raw_records.extend(json.loads(raw_file.read_text(encoding="utf-8"))["data"])

    animes_df = animes_to_dataframe(raw_records)
    genres_df, anime_genres_df = extract_genres(raw_records)
    studios_df, anime_studios_df = extract_studios(raw_records)

    conn = init_db()
    load_animes(conn, animes_df)
    load_genres(conn, genres_df, anime_genres_df)
    load_studios(conn, studios_df, anime_studios_df)
    conn.close()

    print(f"Banco atualizado em {DB_PATH}")
    print(f"arquivos lidos de {raw_dir}: {[f.name for f in raw_files]}")
    print(f"animes: {len(animes_df)}")
    print(f"genres: {len(genres_df)}  |  anime_genres: {len(anime_genres_df)}")
    print(f"studios: {len(studios_df)}  |  anime_studios: {len(anime_studios_df)}")


if __name__ == "__main__":
    load_from_raw_dir()
