"""Generated from Smithy shape ``com.amazonaws.iot#IndexNamesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.index_name

IndexNamesList: TypeAlias = list["capo_iot.types.index_name.IndexName"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> IndexNamesList:
    return [item for item in data if item is not None]
