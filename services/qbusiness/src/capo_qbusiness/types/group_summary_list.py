"""Generated from Smithy shape ``com.amazonaws.qbusiness#GroupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.group_summary

GroupSummaryList: TypeAlias = list["capo_qbusiness.types.group_summary.GroupSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupSummaryList:
    import capo_qbusiness.types.group_summary

    out: GroupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.group_summary._deserialize_json(item))
    return out
