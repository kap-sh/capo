"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#FindingsReportSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.findings_report_summary

FindingsReportSummaries: TypeAlias = list[
    "capo_codeguruprofiler.types.findings_report_summary.FindingsReportSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingsReportSummaries:
    import capo_codeguruprofiler.types.findings_report_summary

    out: FindingsReportSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeguruprofiler.types.findings_report_summary._deserialize_json(item)
        )
    return out
