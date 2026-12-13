#!/bin/sh
# Creates .env from .env.example, filling empty secrets with random values.
set -eu

if [ -f .env ]; then
    echo ".env already exists, leaving it untouched"
    exit 0
fi

hex() { openssl rand -hex "$1"; }

sed \
    -e "s/^POSTGRES_PASSWORD=$/POSTGRES_PASSWORD=$(hex 16)/" \
    -e "s/^METABASE_DB_PASSWORD=$/METABASE_DB_PASSWORD=$(hex 16)/" \
    -e "s/^GARAGE_RPC_SECRET=$/GARAGE_RPC_SECRET=$(hex 32)/" \
    -e "s/^GARAGE_ADMIN_TOKEN=$/GARAGE_ADMIN_TOKEN=$(hex 32)/" \
    -e "s/^S3_ACCESS_KEY_ID=$/S3_ACCESS_KEY_ID=GK$(hex 16)/" \
    -e "s/^S3_SECRET_ACCESS_KEY=$/S3_SECRET_ACCESS_KEY=$(hex 32)/" \
    .env.example > .env

echo ".env created with random secrets"
