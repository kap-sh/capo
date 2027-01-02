"""Generated from Smithy shape ``com.amazonaws.athena#DataCatalogType``."""

from typing import Literal, TypeAlias, cast

DataCatalogType: TypeAlias = Literal[
    "LAMBDA",
    "GLUE",
    "HIVE",
    "FEDERATED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataCatalogType) -> str:
    return value


def _deserialize_json(data: str) -> DataCatalogType:
    return cast(DataCatalogType, data)
