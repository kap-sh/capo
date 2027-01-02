"""Generated from Smithy shape ``com.amazonaws.synthetics#StringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_synthetics.types.string

StringList: TypeAlias = list["capo_synthetics.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> StringList:
    return [item for item in data if item is not None]
