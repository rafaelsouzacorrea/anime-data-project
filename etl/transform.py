"""
Transformacao dos dados brutos (JSON em data/raw/) em DataFrames limpos,
prontos para carregar no banco (ver db/schema.sql).
"""
import pandas as pd


ANIME_COLUMNS = [
    "mal_id", "title", "title_english", "type", "episodes", "score",
    "scored_by", "rank", "popularity", "favorites", "synopsis", "year",
    "season", "status", "source", "image_url",
]


def animes_to_dataframe(raw_records: list[dict]) -> pd.DataFrame:
    """Achata os campos de nivel superior de cada anime em uma linha de tabela.

    Colunas esperadas: mal_id, title, title_english, type, episodes, score,
    scored_by, rank, popularity, favorites, synopsis, year, season, status,
    source, image_url
    """
    rows = []
    for anime in raw_records:
        # images/images.jpg podem vir null (nao so ausentes), por isso o "or {}"
        image_url = ((anime.get("images") or {}).get("jpg") or {}).get("image_url")
        rows.append({
            "mal_id": anime.get("mal_id"),
            "title": anime.get("title"),
            "title_english": anime.get("title_english"),
            "type": anime.get("type"),
            "episodes": anime.get("episodes"),
            "score": anime.get("score"),
            "scored_by": anime.get("scored_by"),
            "rank": anime.get("rank"),
            "popularity": anime.get("popularity"),
            "favorites": anime.get("favorites"),
            "synopsis": anime.get("synopsis"),
            "year": anime.get("year"),
            "season": anime.get("season"),
            "status": anime.get("status"),
            "source": anime.get("source"),
            "image_url": image_url,
        })
    return pd.DataFrame(rows, columns=ANIME_COLUMNS)


def extract_genres(raw_records: list[dict]) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Retorna (genres, anime_genres) a partir do campo raw_records[i]['genres']."""
    genres = {}
    anime_genre_rows = []
    for anime in raw_records:
        mal_id = anime.get("mal_id")
        for genre in anime.get("genres") or []:
            genre_id = genre.get("mal_id")
            genres[genre_id] = genre.get("name")
            anime_genre_rows.append({"mal_id": mal_id, "genre_id": genre_id})

    genres_df = pd.DataFrame(
        [{"genre_id": gid, "name": name} for gid, name in genres.items()],
        columns=["genre_id", "name"],
    )
    anime_genres_df = pd.DataFrame(anime_genre_rows, columns=["mal_id", "genre_id"])
    return genres_df, anime_genres_df


def extract_studios(raw_records: list[dict]) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Retorna (studios, anime_studios) a partir do campo raw_records[i]['studios']."""
    studios = {}
    anime_studio_rows = []
    for anime in raw_records:
        mal_id = anime.get("mal_id")
        for studio in anime.get("studios") or []:
            studio_id = studio.get("mal_id")
            studios[studio_id] = studio.get("name")
            anime_studio_rows.append({"mal_id": mal_id, "studio_id": studio_id})

    studios_df = pd.DataFrame(
        [{"studio_id": sid, "name": name} for sid, name in studios.items()],
        columns=["studio_id", "name"],
    )
    anime_studios_df = pd.DataFrame(anime_studio_rows, columns=["mal_id", "studio_id"])
    return studios_df, anime_studios_df
