"""Generated from Smithy shape ``com.amazonaws.bedrockagent#RedshiftQueryEngineType``."""

from typing import Literal, TypeAlias, cast

RedshiftQueryEngineType: TypeAlias = Literal[
    "SERVERLESS",
    "PROVISIONED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RedshiftQueryEngineType) -> str:
    return value


def _deserialize_json(data: str) -> RedshiftQueryEngineType:
    return cast(RedshiftQueryEngineType, data)
