"""Generated from Smithy shape ``com.amazonaws.workdocs#EntityIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workdocs.types.id_type

EntityIdList: TypeAlias = list["capo_workdocs.types.id_type.IdType"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EntityIdList:
    return [item for item in data if item is not None]
