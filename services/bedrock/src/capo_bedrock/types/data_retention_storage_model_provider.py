"""Generated from Smithy shape ``com.amazonaws.bedrock#DataRetentionStorageModelProvider``."""

from typing import Literal, TypeAlias, cast

"""<p>Model provider owning a retention storage configuration. Clients must tolerate unknown values.</p>"""
DataRetentionStorageModelProvider: TypeAlias = Literal[
    "anthropic",
    "openai",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DataRetentionStorageModelProvider) -> str:
    return value


def _deserialize_json(data: str) -> DataRetentionStorageModelProvider:
    return cast(DataRetentionStorageModelProvider, data)
