from urllib.parse import urlparse, urlunparse

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str
    secret_key: str

    model_config = SettingsConfigDict(env_file=".env")

    @field_validator("database_url")
    @classmethod
    def validator(cls, value: str) -> str:
        parsed_value = urlparse(value)

        if parsed_value.scheme in ("postgres", "postgresql"):
            new_object = parsed_value._replace(scheme="postgresql+asyncpg")
            return urlunparse(new_object)

        return value


settings = Settings()