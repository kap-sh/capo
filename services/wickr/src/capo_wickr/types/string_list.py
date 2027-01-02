"""Generated from Smithy shape ``com.amazonaws.wickr#StringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.generic_string

StringList: TypeAlias = list["capo_wickr.types.generic_string.GenericString"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StringList:
    return [item for item in data if item is not None]
