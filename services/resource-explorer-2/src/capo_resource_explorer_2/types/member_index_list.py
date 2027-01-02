"""Generated from Smithy shape ``com.amazonaws.resourceexplorer2#MemberIndexList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resource_explorer_2.types.member_index

MemberIndexList: TypeAlias = list[
    "capo_resource_explorer_2.types.member_index.MemberIndex"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MemberIndexList:
    import capo_resource_explorer_2.types.member_index

    out: MemberIndexList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resource_explorer_2.types.member_index._deserialize_json(item))
    return out
