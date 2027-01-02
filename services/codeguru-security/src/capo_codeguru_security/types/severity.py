"""Generated from Smithy shape ``com.amazonaws.codegurusecurity#Severity``."""

from typing import Literal, TypeAlias, cast

Severity: TypeAlias = Literal[
    "Critical",
    "High",
    "Medium",
    "Low",
    "Info",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> Severity:
    return cast(Severity, data)
