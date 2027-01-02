"""Generated from Smithy shape ``com.amazonaws.ram#ReplacePermissionAssociationsWorkIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.string

ReplacePermissionAssociationsWorkIdList: TypeAlias = list[
    "capo_ram.types.string.String"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ReplacePermissionAssociationsWorkIdList) -> list:
    return list(value)
