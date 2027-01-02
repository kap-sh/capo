"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#ResourceItemStatus``."""

from typing import Literal, TypeAlias

ResourceItemStatus: TypeAlias = Literal[
    "SUCCESS",
    "FAILED",
    "IN_PROGRESS",
    "SKIPPED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceItemStatus) -> str:
    return value
