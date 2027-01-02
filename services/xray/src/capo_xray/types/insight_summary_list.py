"""Generated from Smithy shape ``com.amazonaws.xray#InsightSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_xray.types.insight_summary

InsightSummaryList: TypeAlias = list["capo_xray.types.insight_summary.InsightSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InsightSummaryList:
    import capo_xray.types.insight_summary

    out: InsightSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_xray.types.insight_summary._deserialize_json(item))
    return out
