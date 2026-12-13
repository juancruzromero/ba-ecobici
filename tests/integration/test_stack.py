"""Checks that the local stack started by `make up` is healthy."""

import json
import urllib.request
import uuid

import boto3
import psycopg
import pytest
from botocore.config import Config

from ecobici.settings import Settings

pytestmark = pytest.mark.integration


@pytest.fixture(scope="module")
def settings() -> Settings:
    return Settings.from_env()


def test_warehouse_has_postgis(settings: Settings):
    with psycopg.connect(settings.postgres.conninfo) as conn:
        row = conn.execute(
            "select extversion from pg_extension where extname = 'postgis'"
        ).fetchone()

    assert row is not None


def test_landing_bucket_accepts_objects(settings: Settings):
    s3 = boto3.client(
        "s3",
        endpoint_url=settings.s3.endpoint_url,
        region_name=settings.s3.region,
        aws_access_key_id=settings.s3.access_key_id,
        aws_secret_access_key=settings.s3.secret_access_key,
        config=Config(s3={"addressing_style": "path"}),
    )
    key = f"_healthcheck/{uuid.uuid4()}.txt"

    s3.put_object(Bucket=settings.s3.landing_bucket, Key=key, Body=b"ok")
    try:
        body = s3.get_object(Bucket=settings.s3.landing_bucket, Key=key)["Body"].read()
    finally:
        s3.delete_object(Bucket=settings.s3.landing_bucket, Key=key)

    assert body == b"ok"


def test_metabase_is_healthy(settings: Settings):
    with urllib.request.urlopen(f"{settings.metabase_url}/api/health", timeout=10) as response:
        assert json.load(response) == {"status": "ok"}
