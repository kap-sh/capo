"""Generated from Smithy shape ``com.amazonaws.lakeformation#ResourceShareType``."""

from typing import Literal, TypeAlias

ResourceShareType: TypeAlias = Literal[
    "FOREIGN",
    "ALL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceShareType) -> str:
    return value
