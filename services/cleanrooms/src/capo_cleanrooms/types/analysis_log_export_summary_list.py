"""Generated from Smithy shape ``com.amazonaws.cleanrooms#AnalysisLogExportSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.analysis_log_export_summary

AnalysisLogExportSummaryList: TypeAlias = list[
    "capo_cleanrooms.types.analysis_log_export_summary.AnalysisLogExportSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AnalysisLogExportSummaryList:
    import capo_cleanrooms.types.analysis_log_export_summary

    out: AnalysisLogExportSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.analysis_log_export_summary._deserialize_json(item)
        )
    return out
