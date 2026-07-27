"""
Dashboard interativo: rankings, exploracao de generos e recomendador.

Rodar com: streamlit run app/streamlit_app.py
"""
import sqlite3
from pathlib import Path

import streamlit as st

DB_PATH = Path(__file__).resolve().parent.parent / "db" / "anime.db"

st.set_page_config(page_title="Anime Data Insights", layout="wide")
st.title("Anime Data Insights")

conn = sqlite3.connect(DB_PATH)

tab_ranking, tab_season, tab_genres, tab_recommend = st.tabs(
    ["Ranking geral", "Temporada atual", "Generos", "Recomendador"]
)

with tab_ranking:
    st.subheader("Top animes de todos os tempos")
    # TODO: SELECT * FROM animes WHERE scored_by > 10000 ORDER BY score DESC LIMIT 50

with tab_season:
    st.subheader("Melhores da temporada atual")
    # TODO

with tab_genres:
    st.subheader("Exploracao por genero")
    # TODO: grafico de distribuicao de notas por genero

with tab_recommend:
    st.subheader("Encontre animes parecidos")
    # TODO: dropdown de selecao + similaridade de cosseno sobre generos

conn.close()
