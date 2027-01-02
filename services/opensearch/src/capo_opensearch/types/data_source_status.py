"""Generated from Smithy shape ``com.amazonaws.opensearch#DataSourceStatus``."""

from typing import Literal, TypeAlias, cast

DataSourceStatus: TypeAlias = Literal[
    "ACTIVE",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataSourceStatus) -> str:
    return value


def _deserialize_json(data: str) -> DataSourceStatus:
    return cast(DataSourceStatus, data)
