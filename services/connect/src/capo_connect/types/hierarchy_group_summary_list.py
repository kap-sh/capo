"""Generated from Smithy shape ``com.amazonaws.connect#HierarchyGroupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.hierarchy_group_summary

HierarchyGroupSummaryList: TypeAlias = list[
    "capo_connect.types.hierarchy_group_summary.HierarchyGroupSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HierarchyGroupSummaryList:
    import capo_connect.types.hierarchy_group_summary

    out: HierarchyGroupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.hierarchy_group_summary._deserialize_json(item))
    return out
