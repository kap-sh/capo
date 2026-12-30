"""Generated from Smithy shape ``com.amazonaws.batch#ServiceJobRecentPreemptedAttemptList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.service_job_preempted_attempt

ServiceJobRecentPreemptedAttemptList: TypeAlias = list[
    "capo_batch.types.service_job_preempted_attempt.ServiceJobPreemptedAttempt"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ServiceJobRecentPreemptedAttemptList:
    import capo_batch.types.service_job_preempted_attempt

    out: ServiceJobRecentPreemptedAttemptList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_batch.types.service_job_preempted_attempt.deserialize_json(item)
        )
    return out
