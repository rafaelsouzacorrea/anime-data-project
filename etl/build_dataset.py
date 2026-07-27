"""
Busca (com cache) as temporadas de YEAR_START a YEAR_END e reconstroi
db/anime.db a partir de todo o cache combinado em data/raw/.

Uso: python etl/build_dataset.py
"""
from extract import fetch_season
from load import load_from_raw_dir

SEASONS = ("winter", "spring", "summer", "fall")
YEAR_START = 2015
YEAR_END = 2025


def fetch_all_seasons(year_start: int = YEAR_START, year_end: int = YEAR_END) -> list[tuple[int, str]]:
    """Busca todas as temporadas de year_start a year_end, inclusive.

    Falhas por temporada individual sao logadas e nao interrompem o lote —
    os resultados ja obtidos ficam cacheados em data/raw/, entao reexecutar
    e barato (so refaz as chamadas que faltaram). Retorna a lista de
    (ano, temporada) que falharam mesmo apos os retries, para reexecucao.
    """
    pending = []
    for year in range(year_start, year_end + 1):
        for season in SEASONS:
            try:
                fetch_season(year, season)
            except Exception as exc:
                print(f"[aviso] falha ao buscar {season} {year}: {exc}")
                pending.append((year, season))
    return pending


if __name__ == "__main__":
    pending = fetch_all_seasons()
    load_from_raw_dir()

    if pending:
        print(f"\n{len(pending)} temporada(s) pendente(s) (rode de novo mais tarde):")
        for year, season in pending:
            print(f"  - {season} {year}")
    else:
        print("\nTodas as temporadas foram buscadas com sucesso.")
