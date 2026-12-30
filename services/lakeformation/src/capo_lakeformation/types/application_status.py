"""Generated from Smithy shape ``com.amazonaws.lakeformation#ApplicationStatus``."""

from typing import Literal, TypeAlias

ApplicationStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def serialize_json(value: ApplicationStatus) -> str:
    return value
