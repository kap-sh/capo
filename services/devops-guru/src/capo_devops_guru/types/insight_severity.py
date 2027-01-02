"""Generated from Smithy shape ``com.amazonaws.devopsguru#InsightSeverity``."""

from typing import Literal, TypeAlias, cast

InsightSeverity: TypeAlias = Literal[
    "LOW",
    "MEDIUM",
    "HIGH",
]


# --- restJson1 ser/de ---
def _serialize_json(value: InsightSeverity) -> str:
    return value


def _deserialize_json(data: str) -> InsightSeverity:
    return cast(InsightSeverity, data)
