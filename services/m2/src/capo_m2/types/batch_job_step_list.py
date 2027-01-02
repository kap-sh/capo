"""Generated from Smithy shape ``com.amazonaws.m2#BatchJobStepList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_m2.types.job_step

BatchJobStepList: TypeAlias = list["capo_m2.types.job_step.JobStep"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchJobStepList:
    import capo_m2.types.job_step

    out: BatchJobStepList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_m2.types.job_step._deserialize_json(item))
    return out
