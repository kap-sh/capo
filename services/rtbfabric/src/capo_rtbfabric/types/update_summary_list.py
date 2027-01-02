"""Generated from Smithy shape ``com.amazonaws.rtbfabric#UpdateSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.update_summary

UpdateSummaryList: TypeAlias = list["capo_rtbfabric.types.update_summary.UpdateSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UpdateSummaryList:
    import capo_rtbfabric.types.update_summary

    out: UpdateSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rtbfabric.types.update_summary._deserialize_json(item))
    return out
