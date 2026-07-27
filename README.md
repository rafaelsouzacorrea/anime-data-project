# Anime Data Insights

Pipeline de dados + dashboard que extrai animes da [API Jikan](https://jikan.moe/),
armazena em um banco relacional e apresenta rankings e recomendações.

**Demo ao vivo:** _(adicionar link do Streamlit Cloud aqui depois do deploy)_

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

- [ ] Extração com cache e retry
- [ ] Modelo de dados (SQLite normalizado)
- [ ] Transformação e carga
- [ ] Rankings (geral e por temporada)
- [ ] Recomendador por similaridade de gêneros
- [ ] Dashboard Streamlit
- [ ] Deploy no Streamlit Community Cloud
