#!/bin/sh
# Creates the Metabase application database and its owner on first start.
set -eu

psql -v ON_ERROR_STOP=1 --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" \
    -v mb_user="$METABASE_DB_USER" -v mb_password="$METABASE_DB_PASSWORD" <<'SQL'
CREATE ROLE :"mb_user" LOGIN PASSWORD :'mb_password';
CREATE DATABASE metabase OWNER :"mb_user";
SQL
