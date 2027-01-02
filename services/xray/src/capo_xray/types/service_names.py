"""Generated from Smithy shape ``com.amazonaws.xray#ServiceNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.string

ServiceNames: TypeAlias = list["capo_xray.types.string.String"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceNames:
    return [item for item in data if item is not None]
