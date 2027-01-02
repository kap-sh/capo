"""Generated from Smithy shape ``com.amazonaws.bedrock#RAGStopSequences``."""

from typing import TypeAlias

RAGStopSequences: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: RAGStopSequences) -> list:
    return list(value)


def _deserialize_json(data: list) -> RAGStopSequences:
    return [item for item in data if item is not None]
