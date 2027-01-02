"""Generated from Smithy shape ``com.amazonaws.bedrock#RetrieveAndGenerateType``."""

from typing import Literal, TypeAlias, cast

RetrieveAndGenerateType: TypeAlias = Literal[
    "KNOWLEDGE_BASE",
    "EXTERNAL_SOURCES",
]


# --- restJson1 ser/de ---
def _serialize_json(value: RetrieveAndGenerateType) -> str:
    return value


def _deserialize_json(data: str) -> RetrieveAndGenerateType:
    return cast(RetrieveAndGenerateType, data)
