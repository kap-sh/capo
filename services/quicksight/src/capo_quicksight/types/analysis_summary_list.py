"""Generated from Smithy shape ``com.amazonaws.quicksight#AnalysisSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.analysis_summary

AnalysisSummaryList: TypeAlias = list[
    "capo_quicksight.types.analysis_summary.AnalysisSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalysisSummaryList:
    import capo_quicksight.types.analysis_summary

    out: AnalysisSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.analysis_summary._deserialize_json(item))
    return out
