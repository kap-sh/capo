"""Generated from Smithy shape ``com.amazonaws.synthetics#GroupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_synthetics.types.group_summary

GroupSummaryList: TypeAlias = list["capo_synthetics.types.group_summary.GroupSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupSummaryList:
    import capo_synthetics.types.group_summary

    out: GroupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_synthetics.types.group_summary._deserialize_json(item))
    return out
