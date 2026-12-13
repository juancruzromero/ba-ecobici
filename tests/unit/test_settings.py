import pytest

from ecobici.settings import MissingSettingsError, Settings

REQUIRED_ENV = {
    "POSTGRES_USER": "ecobici",
    "POSTGRES_PASSWORD": "secret",
    "POSTGRES_DB": "warehouse",
    "S3_ACCESS_KEY_ID": "GK0123",
    "S3_SECRET_ACCESS_KEY": "s3-secret",
}


def test_from_env_reads_required_values():
    settings = Settings.from_env(REQUIRED_ENV)

    assert settings.postgres.user == "ecobici"
    assert settings.postgres.password == "secret"
    assert settings.postgres.database == "warehouse"
    assert settings.s3.access_key_id == "GK0123"
    assert settings.s3.secret_access_key == "s3-secret"


def test_from_env_applies_local_defaults():
    settings = Settings.from_env(REQUIRED_ENV)

    assert settings.postgres.host == "localhost"
    assert settings.postgres.port == 5432
    assert settings.s3.endpoint_url == "http://localhost:3900"
    assert settings.s3.region == "garage"
    assert settings.s3.landing_bucket == "landing"
    assert settings.metabase_url == "http://localhost:3000"


def test_from_env_overrides_defaults():
    env = REQUIRED_ENV | {
        "POSTGRES_HOST": "db",
        "POSTGRES_PORT": "6543",
        "S3_ENDPOINT_URL": "http://storage:3900",
        "S3_LANDING_BUCKET": "raw",
        "METABASE_URL": "http://bi:3000",
    }

    settings = Settings.from_env(env)

    assert settings.postgres.host == "db"
    assert settings.postgres.port == 6543
    assert settings.s3.endpoint_url == "http://storage:3900"
    assert settings.s3.landing_bucket == "raw"
    assert settings.metabase_url == "http://bi:3000"


def test_from_env_reports_every_missing_variable():
    env = {"POSTGRES_USER": "ecobici"}

    with pytest.raises(MissingSettingsError) as error:
        Settings.from_env(env)

    assert error.value.names == (
        "POSTGRES_PASSWORD",
        "POSTGRES_DB",
        "S3_ACCESS_KEY_ID",
        "S3_SECRET_ACCESS_KEY",
    )


def test_empty_values_count_as_missing():
    env = REQUIRED_ENV | {"POSTGRES_PASSWORD": ""}

    with pytest.raises(MissingSettingsError) as error:
        Settings.from_env(env)

    assert error.value.names == ("POSTGRES_PASSWORD",)


def test_conninfo_targets_the_configured_database():
    settings = Settings.from_env(REQUIRED_ENV)

    assert settings.postgres.conninfo == (
        "host=localhost port=5432 dbname=warehouse user=ecobici password=secret"
    )
