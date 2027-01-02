"""Generated from Smithy shape ``com.amazonaws.bedrock#SortModelsBy``."""

from typing import Literal, TypeAlias

SortModelsBy: TypeAlias = Literal["CreationTime",]


# --- restJson1 ser/de ---
def _serialize_json(value: SortModelsBy) -> str:
    return value
