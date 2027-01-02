"""Generated from Smithy shape ``com.amazonaws.databrew#JobRunList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_databrew.types.job_run

JobRunList: TypeAlias = list["capo_databrew.types.job_run.JobRun"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobRunList:
    import capo_databrew.types.job_run

    out: JobRunList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_databrew.types.job_run._deserialize_json(item))
    return out
