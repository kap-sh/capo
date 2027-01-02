"""Generated from Smithy shape ``com.amazonaws.batch#JobStateTimeLimitActions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.job_state_time_limit_action

JobStateTimeLimitActions: TypeAlias = list[
    "capo_batch.types.job_state_time_limit_action.JobStateTimeLimitAction"
]


# --- restJson1 ser/de ---
def _serialize_json(value: JobStateTimeLimitActions) -> list:
    import capo_batch.types.job_state_time_limit_action

    out: list = []
    for item in value:
        out.append(capo_batch.types.job_state_time_limit_action._serialize_json(item))
    return out


def _deserialize_json(data: list) -> JobStateTimeLimitActions:
    import capo_batch.types.job_state_time_limit_action

    out: JobStateTimeLimitActions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.job_state_time_limit_action._deserialize_json(item))
    return out
