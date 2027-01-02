"""Generated from Smithy shape ``com.amazonaws.iot#ScheduledJobRolloutList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.scheduled_job_rollout

ScheduledJobRolloutList: TypeAlias = list[
    "capo_iot.types.scheduled_job_rollout.ScheduledJobRollout"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ScheduledJobRolloutList:
    import capo_iot.types.scheduled_job_rollout

    out: ScheduledJobRolloutList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.scheduled_job_rollout._deserialize_json(item))
    return out
