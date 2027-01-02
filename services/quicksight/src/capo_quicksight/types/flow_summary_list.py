"""Generated from Smithy shape ``com.amazonaws.quicksight#FlowSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.flow_summary

FlowSummaryList: TypeAlias = list["capo_quicksight.types.flow_summary.FlowSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FlowSummaryList:
    import capo_quicksight.types.flow_summary

    out: FlowSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.flow_summary._deserialize_json(item))
    return out
