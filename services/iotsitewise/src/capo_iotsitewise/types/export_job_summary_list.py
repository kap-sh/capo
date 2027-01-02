"""Generated from Smithy shape ``com.amazonaws.iotsitewise#ExportJobSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.export_job_summary

ExportJobSummaryList: TypeAlias = list[
    "capo_iotsitewise.types.export_job_summary.ExportJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExportJobSummaryList:
    import capo_iotsitewise.types.export_job_summary

    out: ExportJobSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.export_job_summary._deserialize_json(item))
    return out
