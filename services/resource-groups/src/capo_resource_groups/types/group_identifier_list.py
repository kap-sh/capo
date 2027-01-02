"""Generated from Smithy shape ``com.amazonaws.resourcegroups#GroupIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_groups.types.group_identifier

GroupIdentifierList: TypeAlias = list[
    "capo_resource_groups.types.group_identifier.GroupIdentifier"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupIdentifierList:
    import capo_resource_groups.types.group_identifier

    out: GroupIdentifierList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resource_groups.types.group_identifier._deserialize_json(item))
    return out
