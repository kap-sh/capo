"""Generated from Smithy shape ``com.amazonaws.backup#CopyJobChildJobsInState``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.copy_job_state
    import capo_backup.types.long

CopyJobChildJobsInState: TypeAlias = dict[
    "capo_backup.types.copy_job_state.CopyJobState", "capo_backup.types.long.Long"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CopyJobChildJobsInState:
    out: CopyJobChildJobsInState = {}
    for key, value in data.items():
        import capo_backup.types.copy_job_state

        if value is None:
            continue
        out[capo_backup.types.copy_job_state._deserialize_json(key)] = value
    return out
