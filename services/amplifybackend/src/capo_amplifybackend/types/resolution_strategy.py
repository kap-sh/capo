"""Generated from Smithy shape ``com.amazonaws.amplifybackend#ResolutionStrategy``."""

from typing import Literal, TypeAlias, cast

ResolutionStrategy: TypeAlias = Literal[
    "OPTIMISTIC_CONCURRENCY",
    "LAMBDA",
    "AUTOMERGE",
    "NONE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResolutionStrategy) -> str:
    return value


def _deserialize_json(data: str) -> ResolutionStrategy:
    return cast(ResolutionStrategy, data)
