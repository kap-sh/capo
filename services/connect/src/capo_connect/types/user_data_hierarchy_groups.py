"""Generated from Smithy shape ``com.amazonaws.connect#UserDataHierarchyGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.hierarchy_group_id

UserDataHierarchyGroups: TypeAlias = list[
    "capo_connect.types.hierarchy_group_id.HierarchyGroupId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UserDataHierarchyGroups) -> list:
    return list(value)
