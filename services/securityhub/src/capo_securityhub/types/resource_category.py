"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourceCategory``."""

from typing import Literal, TypeAlias, cast

ResourceCategory: TypeAlias = Literal[
    "Compute",
    "Database",
    "Storage",
    "Code",
    "AI/ML",
    "Identity",
    "Network",
    "Messaging",
    "Other",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> ResourceCategory:
    return cast(ResourceCategory, data)
