"""Generated from Smithy shape ``com.amazonaws.backup#ReportJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.report_job

ReportJobList: TypeAlias = list["capo_backup.types.report_job.ReportJob"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ReportJobList:
    import capo_backup.types.report_job

    out: ReportJobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.report_job.deserialize_json(item))
    return out
