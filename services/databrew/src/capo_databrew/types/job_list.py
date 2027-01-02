"""Generated from Smithy shape ``com.amazonaws.databrew#JobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_databrew.types.job

JobList: TypeAlias = list["capo_databrew.types.job.Job"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobList:
    import capo_databrew.types.job

    out: JobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_databrew.types.job._deserialize_json(item))
    return out
