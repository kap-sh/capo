"""Generated from Smithy shape ``com.amazonaws.costexplorer#AnalysisSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cost_explorer.types.analysis_summary

AnalysisSummaryList: TypeAlias = list[
    "capo_cost_explorer.types.analysis_summary.AnalysisSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AnalysisSummaryList:
    import capo_cost_explorer.types.analysis_summary

    out: AnalysisSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cost_explorer.types.analysis_summary._deserialize_aws_json_1_1(item)
        )
    return out
