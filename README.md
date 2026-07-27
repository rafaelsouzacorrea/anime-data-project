# Anime Data Insights

Pipeline de dados + dashboard que extrai animes da [API Jikan](https://jikan.moe/),
armazena em um banco relacional normalizado e apresenta rankings e
recomendações por similaridade de gêneros.

**Demo ao vivo:** [rafaelcorrea-animes.streamlit.app](https://rafaelcorrea-animes.streamlit.app/)

## O que o app faz

- **Ranking geral**: top animes de todos os tempos, filtrando por um mínimo
  de avaliações para evitar viés de amostra pequena
- **Temporada atual**: ranking da temporada mais recente disponível no banco
- **Exploração por gênero**: nota média e distribuição de notas por gênero,
  com contagem de amostras (`n=`) visível para deixar claro quando uma
  média vem de poucos exemplos
- **Recomendador**: dado um anime, sugere títulos parecidos por
  similaridade de cosseno sobre os gêneros, validado por comparação manual
  com as recomendações da própria comunidade do MyAnimeList

## Arquitetura

```
Jikan API → Extração (cache + retry) → Transformação (pandas) →
SQLite (schema normalizado) → Rankings / Recomendador → Streamlit → Deploy
```

- **Extração**: `requests` com cache em disco e retry com backoff
  exponencial, cobrindo tanto rate limit (429) quanto erros transientes de
  servidor (5xx) — a API Jikan tem instabilidade upstream conhecida contra
  o MyAnimeList, então esse tratamento não é opcional
- **Banco**: SQLite normalizado em 5 tabelas (`animes`, `genres`,
  `anime_genres`, `studios`, `anime_studios`), relações N:N entre animes e
  seus gêneros/estúdios
- **Recomendador**: matriz binária anime × gênero, similaridade de cosseno
  (scikit-learn)
- **Dashboard**: Streamlit, publicado no Streamlit Community Cloud

## Como rodar localmente

```bash
pip install -r requirements.txt

# 1. Extrair dados (salva cache em data/raw/)
python etl/extract.py --top --pages 10
python etl/build_dataset.py  # amplia com múltiplas temporadas (2015-2025)

# 2. Carregar no banco
python etl/load.py

# 3. Rodar o dashboard
streamlit run app/streamlit_app.py
```

## Estrutura

```
anime-data-project/
├── etl/                extração, transformação e carga
│   ├── extract.py
│   ├── transform.py
│   ├── load.py
│   └── build_dataset.py   coleta ampliada por temporada
├── data/raw/           cache dos JSONs da API (não versionado)
├── db/                 schema.sql e o banco SQLite (versionado como snapshot)
├── analysis/           testes e notebooks de EDA
├── app/
│   ├── streamlit_app.py
│   └── recommend.py
└── CLAUDE.md            contexto do projeto para o Claude Code
```

## Limitações conhecidas

- O ranking geral (`/top/anime`) é naturalmente enviesado para notas altas,
  já que só retorna os animes mais bem avaliados do catálogo. Para corrigir
  isso, o dataset foi ampliado com dados por temporada (`/seasons/`), que
  dão uma amostra mais representativa da população real de animes
  (incluindo títulos medianos e ruins, não só os melhores).
- A ampliação completa (44 combinações ano/temporada, 2015–2025) depende da
  estabilidade da API Jikan contra o MyAnimeList, que tem instabilidade
  intermitente documentada publicamente. O pipeline trata falhas
  individuais sem interromper a coleta inteira, e pode ser reexecutado a
  qualquer momento — chamadas já bem-sucedidas ficam em cache e não são
  refeitas.

## Roadmap

- [x] Extração com cache e retry (incluindo resiliência a erros 5xx)
- [x] Modelo de dados (SQLite normalizado)
- [x] Transformação e carga
- [x] Rankings (geral e por temporada)
- [x] Recomendador por similaridade de gêneros
- [x] Dashboard Streamlit
- [x] Deploy no Streamlit Community Cloud
- [ ] Expansão completa do dataset por temporada (em andamento, sujeito à
      estabilidade da API upstream)
