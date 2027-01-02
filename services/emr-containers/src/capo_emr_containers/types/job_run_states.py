"""Generated from Smithy shape ``com.amazonaws.emrcontainers#JobRunStates``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_containers.types.job_run_state

JobRunStates: TypeAlias = list["capo_emr_containers.types.job_run_state.JobRunState"]


# --- restJson1 ser/de ---
def _serialize_json(value: JobRunStates) -> list:
    import capo_emr_containers.types.job_run_state

    out: list = []
    for item in value:
        out.append(capo_emr_containers.types.job_run_state._serialize_json(item))
    return out
