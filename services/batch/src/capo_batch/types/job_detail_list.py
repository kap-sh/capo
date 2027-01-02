"""Generated from Smithy shape ``com.amazonaws.batch#JobDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.job_detail

JobDetailList: TypeAlias = list["capo_batch.types.job_detail.JobDetail"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobDetailList:
    import capo_batch.types.job_detail

    out: JobDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.job_detail._deserialize_json(item))
    return out
