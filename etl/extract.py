"""
Extracao de dados da API Jikan (https://api.jikan.moe/v4).

Uso:
    python etl/extract.py --top --pages 5
    python etl/extract.py --season 2026 spring
"""
import argparse
import json
import time
from pathlib import Path

import requests

BASE_URL = "https://api.jikan.moe/v4"
CACHE_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
REQUEST_DELAY_SECONDS = 1.0  # respeita o rate limit, ajuste se necessario
MAX_RETRIES = 3


def _cached_get(endpoint: str, params: dict | None = None) -> dict:
    """Faz GET em um endpoint da Jikan, com cache em disco e retry com backoff."""
    params = params or {}
    cache_key = endpoint.strip("/").replace("/", "_")
    if params:
        cache_key += "_" + "_".join(f"{k}{v}" for k, v in params.items())
    cache_file = CACHE_DIR / f"{cache_key}.json"

    if cache_file.exists():
        return json.loads(cache_file.read_text(encoding="utf-8"))

    url = f"{BASE_URL}{endpoint}"
    for attempt in range(1, MAX_RETRIES + 1):
        # forca gzip/deflate: a API da Jikan retorna 504 quando o urllib3
        # oferece "zstd" no Accept-Encoding (comportamento observado em prod)
        response = requests.get(
            url, params=params, timeout=30,
            headers={"Accept-Encoding": "gzip, deflate"},
        )
        if response.status_code in (429, 502, 503, 504):
            wait = 2 ** attempt
            print(f"Erro {response.status_code}, tentando novamente em {wait}s...")
            time.sleep(wait)
            continue
        response.raise_for_status()
        data = response.json()

        CACHE_DIR.mkdir(parents=True, exist_ok=True)
        cache_file.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        time.sleep(REQUEST_DELAY_SECONDS)
        return data

    raise RuntimeError(f"Falha ao buscar {url} apos {MAX_RETRIES} tentativas")


def fetch_top_anime(pages: int = 5) -> list[dict]:
    """Busca o ranking geral de animes (/top/anime), paginado."""
    results = []
    for n in range(1, pages + 1):
        data = _cached_get("/top/anime", {"page": n})
        page_data = data["data"]
        if not page_data:
            break
        results.extend(page_data)
    return results


def fetch_season(year: int, season: str) -> list[dict]:
    """Busca todos os animes de uma temporada (/seasons/{year}/{season})."""
    data = _cached_get(f"/seasons/{year}/{season}")
    return data["data"]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--top", action="store_true", help="Busca o ranking geral")
    parser.add_argument("--pages", type=int, default=5)
    parser.add_argument("--season", nargs=2, metavar=("ANO", "TEMPORADA"))
    args = parser.parse_args()

    if args.top:
        fetch_top_anime(pages=args.pages)
    if args.season:
        fetch_season(int(args.season[0]), args.season[1])
