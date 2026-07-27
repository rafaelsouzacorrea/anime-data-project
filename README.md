# Anime Data Insights

Pipeline de dados + dashboard que extrai animes da [API Jikan](https://jikan.moe/),
armazena em um banco relacional e apresenta rankings e recomendações.

**Demo ao vivo:** https://rafaelcorrea-animes.streamlit.app/

## Arquitetura

Jikan API → Extração (Python + cache) → Transformação (pandas) →
SQLite (schema normalizado) → Rankings/Recomendador → Dashboard Streamlit

## Como rodar

```bash
pip install -r requirements.txt

# 1. Extrair dados (salva cache em data/raw/)
python etl/extract.py --top --pages 5
python etl/extract.py --season 2026 spring

# 2. Transformar e carregar no banco
python etl/load.py

# 3. Rodar o dashboard
streamlit run app/streamlit_app.py
```

## Estrutura

```
anime-data-project/
├── etl/              extração, transformação e carga
├── data/raw/         cache dos JSONs da API (não versionado)
├── db/                schema.sql e o banco SQLite
├── analysis/          notebooks de EDA
├── app/               dashboard Streamlit
└── CLAUDE.md          contexto do projeto para o Claude Code
```

## Roadmap

- [x] Extração com cache e retry
- [x] Modelo de dados (SQLite normalizado)
- [x] Transformação e carga
- [x] Rankings (geral e por temporada)
- [x] Recomendador por similaridade de gêneros
- [x] Dashboard Streamlit
- [x] Deploy no Streamlit Community Cloud
