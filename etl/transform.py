"""
Transformacao dos dados brutos (JSON em data/raw/) em DataFrames limpos,
prontos para carregar no banco (ver db/schema.sql).
"""
import pandas as pd


def animes_to_dataframe(raw_records: list[dict]) -> pd.DataFrame:
    """Achata os campos de nivel superior de cada anime em uma linha de tabela.

    Colunas esperadas: mal_id, title, title_english, type, episodes, score,
    scored_by, rank, popularity, favorites, synopsis, year, season, status,
    source, image_url
    """
    raise NotImplementedError


def extract_genres(raw_records: list[dict]) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Retorna (genres, anime_genres) a partir do campo raw_records[i]['genres']."""
    raise NotImplementedError


def extract_studios(raw_records: list[dict]) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Retorna (studios, anime_studios) a partir do campo raw_records[i]['studios']."""
    raise NotImplementedError
