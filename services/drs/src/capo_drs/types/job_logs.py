"""Generated from Smithy shape ``com.amazonaws.drs#JobLogs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.job_log

JobLogs: TypeAlias = list["capo_drs.types.job_log.JobLog"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobLogs:
    import capo_drs.types.job_log

    out: JobLogs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_drs.types.job_log._deserialize_json(item))
    return out
