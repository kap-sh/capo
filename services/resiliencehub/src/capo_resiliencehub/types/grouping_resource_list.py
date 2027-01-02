"""Generated from Smithy shape ``com.amazonaws.resiliencehub#GroupingResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehub.types.grouping_resource

GroupingResourceList: TypeAlias = list[
    "capo_resiliencehub.types.grouping_resource.GroupingResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupingResourceList:
    import capo_resiliencehub.types.grouping_resource

    out: GroupingResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehub.types.grouping_resource._deserialize_json(item))
    return out
