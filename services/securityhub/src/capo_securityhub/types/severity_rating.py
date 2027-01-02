"""Generated from Smithy shape ``com.amazonaws.securityhub#SeverityRating``."""

from typing import Literal, TypeAlias, cast

SeverityRating: TypeAlias = Literal[
    "LOW",
    "MEDIUM",
    "HIGH",
    "CRITICAL",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> SeverityRating:
    return cast(SeverityRating, data)
