"""Generated from Smithy shape ``com.amazonaws.resiliencehub#ResourceImportStrategyType``."""

from typing import Literal, TypeAlias

ResourceImportStrategyType: TypeAlias = Literal[
    "AddOnly",
    "ReplaceAll",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceImportStrategyType) -> str:
    return value
