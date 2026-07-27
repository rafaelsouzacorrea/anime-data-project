"""
Carrega os DataFrames transformados no banco SQLite (ver db/schema.sql).
"""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "db" / "anime.db"
SCHEMA_PATH = Path(__file__).resolve().parent.parent / "db" / "schema.sql"


def init_db() -> sqlite3.Connection:
    """Cria o banco (se nao existir) e aplica o schema."""
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA_PATH.read_text(encoding="utf-8"))
    return conn


def load_animes(conn: sqlite3.Connection, animes_df) -> None:
    # dica: animes_df.to_sql("animes", conn, if_exists="replace", index=False)
    raise NotImplementedError


def load_genres(conn: sqlite3.Connection, genres_df, anime_genres_df) -> None:
    raise NotImplementedError


def load_studios(conn: sqlite3.Connection, studios_df, anime_studios_df) -> None:
    raise NotImplementedError


if __name__ == "__main__":
    conn = init_db()
    print(f"Banco inicializado em {DB_PATH}")
    conn.close()
