"""Generated from Smithy shape ``com.amazonaws.eks#InsightSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.insight_summary

InsightSummaries: TypeAlias = list["capo_eks.types.insight_summary.InsightSummary"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> InsightSummaries:
    import capo_eks.types.insight_summary

    out: InsightSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.insight_summary.deserialize_json(item))
    return out
