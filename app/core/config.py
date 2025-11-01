from pydantic import BaseModel
from pydantic_settings import BaseSettings, SettingsConfigDict


class RunConfig(BaseModel):
    host: str = "0.0.0.0"
    port: int = 8000
    reload: bool = True


class PrefixConfig(BaseModel):
    api: str = "/api"


class BinanceConfig(BaseModel):
    all_pairs_key_url: str
    pair_key_url: str
    pairs_limit: int


class Settings(BaseSettings):
    prefix: PrefixConfig = PrefixConfig()
    run: RunConfig = RunConfig()
    binance: BinanceConfig

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_nested_delimiter="__",
        extra="ignore",
    )


settings = Settings()
