"""
Checagem visual do recomendador: compara get_similar_animes() (similaridade
de cosseno sobre generos, local) com as recomendacoes da comunidade do
MyAnimeList (/anime/{mal_id}/recommendations, via cache da Jikan).

Nao precisa bater exatamente - e so pra eu conferir se o recomendador local
faz algum sentido.

Uso: python analysis/test_recommend.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.recommend import get_similar_animes
from etl.extract import _cached_get

FMA_BROTHERHOOD_MAL_ID = 5114

local_results = get_similar_animes(FMA_BROTHERHOOD_MAL_ID, top_n=10)

community_data = _cached_get(f"/anime/{FMA_BROTHERHOOD_MAL_ID}/recommendations")
community_titles = [entry["entry"]["title"] for entry in community_data["data"][:10]]

print(f"Similares por genero (local) a mal_id={FMA_BROTHERHOOD_MAL_ID}:")
print(local_results.to_string(index=False))

print("\nRecomendados pela comunidade MAL (Jikan /recommendations):")
for i, title in enumerate(community_titles, start=1):
    print(f"{i}. {title}")
