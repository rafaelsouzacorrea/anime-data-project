# Anime Data Insights

Pipeline de dados que extrai animes da API Jikan, armazena em SQLite e
apresenta rankings + recomendações num dashboard Streamlit.

## Contexto da API
- Base: https://api.jikan.moe/v4, sem autenticação
- Endpoints principais: /top/anime (ranking geral, paginado), /seasons/{ano}/{temporada}
- Rate limit aproximado: 60 req/min — SEMPRE usar o cache em data/raw/ e
  respeitar o delay entre chamadas em etl/extract.py. Nunca remover o cache
  do .gitignore.
- Sob carga, a Jikan retorna 502/503/504 (não só 429); o retry com backoff
  em `_cached_get` (etl/extract.py) cobre todos esses códigos.
- Documentação: https://docs.api.jikan.moe/

## Estrutura
- etl/extract.py — busca dados da API, salva JSON bruto em data/raw/
- etl/transform.py — limpa e normaliza com pandas
- etl/load.py — carrega em db/anime.db seguindo db/schema.sql
- app/streamlit_app.py — dashboard (rankings, gêneros, recomendador)
- analysis/ — notebooks de EDA

## Banco de dados
- SQLite em db/anime.db, schema em db/schema.sql
- Tabelas: animes, genres, anime_genres (N:N), studios, anime_studios (N:N)
- Ao mudar o schema, atualize db/schema.sql e regenere o banco (não editar
  o .db diretamente)

## Comandos
- Instalar dependências: `pip install -r requirements.txt`
- Extrair dados: `python etl/extract.py --top --pages 5`
- Rodar o app: `streamlit run app/streamlit_app.py`

## Convenções
- snake_case para nomes de coluna e funções
- Funções de transformação sempre recebem/retornam pandas DataFrame
- Ranking geral só considera animes com scored_by > 10000 (evita vieses de
  amostra pequena)

## Commits
- Siga Conventional Commits: `tipo(escopo): descrição`
  - tipos: feat, fix, refactor, docs, test, chore
  - exemplo: `feat(etl): adiciona retry para erros 5xx da Jikan`
- Mensagens em português, no imperativo
- Não incluir linha de Co-Authored-By ou "Generated with Claude Code"
