import json
from pathlib import Path
from typing import Any, Iterable


class DataStore:
    """Simple JSON-backed data store."""

    def __init__(self, base_path: Path) -> None:
        self.base_path = base_path
        self.base_path.mkdir(parents=True, exist_ok=True)

    def _path_for(self, filename: str) -> Path:
        return self.base_path / filename

    def read_json(self, filename: str, default: Any) -> Any:
        path = self._path_for(filename)
        if not path.exists():
            return default

        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def write_json(self, filename: str, data: Any) -> None:
        path = self._path_for(filename)
        with path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=2)

    def append_json(self, filename: str, item: Any) -> Any:
        data = self.read_json(filename, default=[])
        if not isinstance(data, Iterable) or isinstance(data, (str, bytes, bytearray)):
            raise ValueError(f"Cannot append to non-list JSON file: {filename}")

        data = list(data)
        data.append(item)
        self.write_json(filename, data)
        return item
