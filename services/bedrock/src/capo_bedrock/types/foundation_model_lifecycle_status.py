"""Generated from Smithy shape ``com.amazonaws.bedrock#FoundationModelLifecycleStatus``."""

from typing import Literal, TypeAlias, cast

FoundationModelLifecycleStatus: TypeAlias = Literal[
    "ACTIVE",
    "LEGACY",
]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> FoundationModelLifecycleStatus:
    return cast(FoundationModelLifecycleStatus, data)
