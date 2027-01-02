"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#EngineType``."""

from typing import Literal, TypeAlias, cast

EngineType: TypeAlias = Literal[
    "OpenSearch",
    "Elasticsearch",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EngineType) -> str:
    return value


def _deserialize_json(data: str) -> EngineType:
    return cast(EngineType, data)
