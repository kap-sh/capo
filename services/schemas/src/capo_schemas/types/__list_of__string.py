"""Generated from Smithy shape ``com.amazonaws.schemas#__listOf__string``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_schemas.types.__string

__listOf__string: TypeAlias = list["capo_schemas.types.__string.__string"]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOf__string) -> list:
    return list(value)
