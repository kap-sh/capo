"""Generated from Smithy shape ``com.amazonaws.wickr#AppIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.generic_string

AppIds: TypeAlias = list["capo_wickr.types.generic_string.GenericString"]


# --- restJson1 ser/de ---
def _serialize_json(value: AppIds) -> list:
    return list(value)
