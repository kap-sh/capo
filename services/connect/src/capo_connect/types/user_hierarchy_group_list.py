"""Generated from Smithy shape ``com.amazonaws.connect#UserHierarchyGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.hierarchy_group

UserHierarchyGroupList: TypeAlias = list[
    "capo_connect.types.hierarchy_group.HierarchyGroup"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UserHierarchyGroupList:
    import capo_connect.types.hierarchy_group

    out: UserHierarchyGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.hierarchy_group._deserialize_json(item))
    return out
