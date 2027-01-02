"""Generated from Smithy shape ``com.amazonaws.drs#IPsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.bounded_string

IPsList: TypeAlias = list["capo_drs.types.bounded_string.BoundedString"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IPsList:
    return [item for item in data if item is not None]
