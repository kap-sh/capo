"""Generated from Smithy shape ``com.amazonaws.resiliencehub#Row``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.string255

Row: TypeAlias = list["capo_resiliencehub.types.string255.String255"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Row:
    return [item for item in data if item is not None]
