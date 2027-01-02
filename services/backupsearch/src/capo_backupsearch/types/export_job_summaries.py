"""Generated from Smithy shape ``com.amazonaws.backupsearch#ExportJobSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backupsearch.types.export_job_summary

ExportJobSummaries: TypeAlias = list[
    "capo_backupsearch.types.export_job_summary.ExportJobSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ExportJobSummaries:
    import capo_backupsearch.types.export_job_summary

    out: ExportJobSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backupsearch.types.export_job_summary._deserialize_json(item))
    return out
