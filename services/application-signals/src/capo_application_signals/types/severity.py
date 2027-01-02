"""Generated from Smithy shape ``com.amazonaws.applicationsignals#Severity``."""

from typing import Literal, TypeAlias, cast

Severity: TypeAlias = Literal[
    "CRITICAL",
    "HIGH",
    "MEDIUM",
    "LOW",
    "NONE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> Severity:
    return cast(Severity, data)
