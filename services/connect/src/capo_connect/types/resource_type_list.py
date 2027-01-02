"""Generated from Smithy shape ``com.amazonaws.connect#ResourceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.string

ResourceTypeList: TypeAlias = list["capo_connect.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceTypeList) -> list:
    return list(value)
