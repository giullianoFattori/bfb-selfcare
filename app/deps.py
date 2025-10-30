from functools import lru_cache

from .config import Settings
from .store import DataStore


@lru_cache
def get_settings() -> Settings:
    return Settings()


def get_data_store() -> DataStore:
    settings = get_settings()
    return DataStore(settings.data_dir)
