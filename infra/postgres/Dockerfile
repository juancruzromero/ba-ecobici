# Official Postgres image plus PostGIS from the PostgreSQL apt repository.
# Debian instead of alpine: the official postgis/postgis images are amd64-only,
# and the apt repository ships PostGIS (and h3-pg, needed later) for amd64 and arm64.
FROM postgres:18-trixie

RUN apt-get update \
    && apt-get install -y --no-install-recommends postgresql-18-postgis-3 \
    && rm -rf /var/lib/apt/lists/*
