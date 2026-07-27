"""
Dashboard interativo: rankings, exploracao de generos e recomendador.

Rodar com: streamlit run app/streamlit_app.py
"""
import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from recommend import get_similar_animes

DB_PATH = Path(__file__).resolve().parent.parent / "db" / "anime.db"

st.set_page_config(page_title="Anime Data Insights", layout="wide")
st.title("Anime Data Insights")

conn = sqlite3.connect(DB_PATH)

tab_ranking, tab_season, tab_genres, tab_recommend = st.tabs(
    ["Ranking geral", "Temporada atual", "Generos", "Recomendador"]
)

with tab_ranking:
    st.subheader("Top animes de todos os tempos")
    ranking_df = pd.read_sql(
        """
        SELECT title, image_url, score, year
        FROM animes
        WHERE scored_by > 10000
        ORDER BY score DESC
        LIMIT 50
        """,
        conn,
    )
    st.dataframe(
        ranking_df,
        column_config={
            "image_url": st.column_config.ImageColumn("Capa"),
            "title": "Titulo",
            "score": st.column_config.NumberColumn("Nota", format="%.2f"),
            "year": st.column_config.NumberColumn("Ano", format="%d"),
        },
        hide_index=True,
        use_container_width=True,
    )

with tab_season:
    st.subheader("Melhores da temporada atual")
    latest = conn.execute(
        """
        SELECT year, season
        FROM animes
        WHERE year IS NOT NULL AND season IS NOT NULL
        ORDER BY year DESC,
                 CASE season
                     WHEN 'fall' THEN 4
                     WHEN 'summer' THEN 3
                     WHEN 'spring' THEN 2
                     WHEN 'winter' THEN 1
                     ELSE 0
                 END DESC
        LIMIT 1
        """
    ).fetchone()

    if latest is None:
        st.info("Nenhuma temporada encontrada no banco.")
    else:
        latest_year, latest_season = latest
        st.caption(f"Temporada mais recente: {latest_season} {latest_year}")
        season_df = pd.read_sql(
            """
            SELECT title, image_url, score, year
            FROM animes
            WHERE scored_by > 10000 AND year = ? AND season = ?
            ORDER BY score DESC
            LIMIT 50
            """,
            conn,
            params=(latest_year, latest_season),
        )
        st.dataframe(
            season_df,
            column_config={
                "image_url": st.column_config.ImageColumn("Capa"),
                "title": "Titulo",
                "score": st.column_config.NumberColumn("Nota", format="%.2f"),
                "year": st.column_config.NumberColumn("Ano", format="%d"),
            },
            hide_index=True,
            use_container_width=True,
        )

with tab_genres:
    st.subheader("Exploracao por genero")
    genre_scores_df = pd.read_sql(
        """
        SELECT g.name AS genre, a.score AS score
        FROM anime_genres ag
        JOIN genres g ON g.genre_id = ag.genre_id
        JOIN animes a ON a.mal_id = ag.mal_id
        WHERE a.scored_by > 10000 AND a.score IS NOT NULL
        """,
        conn,
    )

    avg_by_genre = (
        genre_scores_df.groupby("genre")
        .agg(score=("score", "mean"), count=("score", "count"))
        .reset_index()
        .sort_values("score", ascending=False)
    )
    fig_avg = px.bar(
        avg_by_genre,
        x="genre",
        y="score",
        text="count",
        title="Nota media por genero",
        labels={"genre": "Genero", "score": "Nota media"},
    )
    fig_avg.update_traces(
        texttemplate="n=%{text}",
        textposition="outside",
        hovertemplate="<b>%{x}</b><br>Nota media: %{y:.2f}<br>Qtd. animes: %{text}<extra></extra>",
    )
    st.plotly_chart(fig_avg, use_container_width=True)

    genre_options = sorted(genre_scores_df["genre"].unique())
    selected_genre = st.selectbox("Filtrar distribuicao por genero", genre_options)
    filtered_df = genre_scores_df[genre_scores_df["genre"] == selected_genre]
    fig_box = px.box(
        filtered_df,
        y="score",
        title=f"Distribuicao de notas: {selected_genre}",
        labels={"score": "Nota"},
    )
    st.plotly_chart(fig_box, use_container_width=True)

with tab_recommend:
    st.subheader("Encontre animes parecidos")
    titles_df = pd.read_sql(
        "SELECT mal_id, title FROM animes ORDER BY title", conn
    )
    selected_title = st.selectbox("Escolha um anime", titles_df["title"])
    selected_id = int(
        titles_df.loc[titles_df["title"] == selected_title, "mal_id"].iloc[0]
    )

    try:
        similar_df = get_similar_animes(selected_id)
    except ValueError as exc:
        st.warning(str(exc))
    else:
        images_df = pd.read_sql(
            "SELECT mal_id, image_url FROM animes WHERE mal_id IN ({})".format(
                ",".join(str(i) for i in similar_df["mal_id"])
            ),
            conn,
        )
        similar_df = similar_df.merge(images_df, on="mal_id", how="left")

        cols = st.columns(5)
        for idx, row in similar_df.iterrows():
            with cols[idx % 5]:
                if row["image_url"]:
                    st.image(row["image_url"], use_container_width=True)
                st.markdown(f"**{row['title']}**")
                st.caption(f"Nota: {row['score']:.2f} | Similaridade: {row['similarity']:.2f}")

conn.close()
