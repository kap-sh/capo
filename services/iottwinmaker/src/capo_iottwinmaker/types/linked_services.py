"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#LinkedServices``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.linked_service

LinkedServices: TypeAlias = list["capo_iottwinmaker.types.linked_service.LinkedService"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LinkedServices:
    return [item for item in data if item is not None]
