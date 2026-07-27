-- Schema do banco de dados de animes
-- Modelo normalizado: animes <N:N> genres, animes <N:N> studios

CREATE TABLE IF NOT EXISTS animes (
    mal_id          INTEGER PRIMARY KEY,
    title           TEXT NOT NULL,
    title_english   TEXT,
    type            TEXT,
    episodes        INTEGER,
    score           REAL,
    scored_by       INTEGER,
    rank            INTEGER,
    popularity      INTEGER,
    favorites       INTEGER,
    synopsis        TEXT,
    year            INTEGER,
    season          TEXT,
    status          TEXT,
    source          TEXT,
    image_url       TEXT,
    updated_at      TEXT
);

CREATE TABLE IF NOT EXISTS genres (
    genre_id        INTEGER PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS anime_genres (
    mal_id          INTEGER NOT NULL REFERENCES animes(mal_id),
    genre_id        INTEGER NOT NULL REFERENCES genres(genre_id),
    PRIMARY KEY (mal_id, genre_id)
);

CREATE TABLE IF NOT EXISTS studios (
    studio_id       INTEGER PRIMARY KEY,
    name            TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS anime_studios (
    mal_id          INTEGER NOT NULL REFERENCES animes(mal_id),
    studio_id       INTEGER NOT NULL REFERENCES studios(studio_id),
    PRIMARY KEY (mal_id, studio_id)
);

CREATE INDEX IF NOT EXISTS idx_animes_score ON animes(score);
CREATE INDEX IF NOT EXISTS idx_animes_year_season ON animes(year, season);
