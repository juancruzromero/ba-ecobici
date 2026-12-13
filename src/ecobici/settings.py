"""Runtime settings read from environment variables."""

import os
from collections.abc import Mapping
from dataclasses import dataclass

REQUIRED = (
    "POSTGRES_USER",
    "POSTGRES_PASSWORD",
    "POSTGRES_DB",
    "S3_ACCESS_KEY_ID",
    "S3_SECRET_ACCESS_KEY",
)


class MissingSettingsError(RuntimeError):
    def __init__(self, names: tuple[str, ...]) -> None:
        self.names = names
        super().__init__(f"Missing environment variables: {', '.join(names)}")


@dataclass(frozen=True)
class PostgresSettings:
    host: str
    port: int
    user: str
    password: str
    database: str

    @property
    def conninfo(self) -> str:
        return (
            f"host={self.host} port={self.port} dbname={self.database} "
            f"user={self.user} password={self.password}"
        )


@dataclass(frozen=True)
class S3Settings:
    endpoint_url: str
    region: str
    access_key_id: str
    secret_access_key: str
    landing_bucket: str


@dataclass(frozen=True)
class Settings:
    postgres: PostgresSettings
    s3: S3Settings
    metabase_url: str

    @classmethod
    def from_env(cls, env: Mapping[str, str] = os.environ) -> "Settings":
        missing = tuple(name for name in REQUIRED if not env.get(name))
        if missing:
            raise MissingSettingsError(missing)

        return cls(
            postgres=PostgresSettings(
                host=env.get("POSTGRES_HOST", "localhost"),
                port=int(env.get("POSTGRES_PORT", "5432")),
                user=env["POSTGRES_USER"],
                password=env["POSTGRES_PASSWORD"],
                database=env["POSTGRES_DB"],
            ),
            s3=S3Settings(
                endpoint_url=env.get("S3_ENDPOINT_URL", "http://localhost:3900"),
                region=env.get("S3_REGION", "garage"),
                access_key_id=env["S3_ACCESS_KEY_ID"],
                secret_access_key=env["S3_SECRET_ACCESS_KEY"],
                landing_bucket=env.get("S3_LANDING_BUCKET", "landing"),
            ),
            metabase_url=env.get("METABASE_URL", "http://localhost:3000"),
        )
