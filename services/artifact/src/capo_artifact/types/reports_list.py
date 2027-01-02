"""Generated from Smithy shape ``com.amazonaws.artifact#ReportsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_artifact.types.report_summary

ReportsList: TypeAlias = list["capo_artifact.types.report_summary.ReportSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ReportsList:
    import capo_artifact.types.report_summary

    out: ReportsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_artifact.types.report_summary._deserialize_json(item))
    return out
