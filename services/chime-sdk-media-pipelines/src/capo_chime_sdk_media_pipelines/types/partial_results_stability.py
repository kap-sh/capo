"""Generated from Smithy shape ``com.amazonaws.chimesdkmediapipelines#PartialResultsStability``."""

from typing import Literal, TypeAlias, cast

PartialResultsStability: TypeAlias = Literal[
    "high",
    "medium",
    "low",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PartialResultsStability) -> str:
    return value


def _deserialize_json(data: str) -> PartialResultsStability:
    return cast(PartialResultsStability, data)
