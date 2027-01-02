"""Generated from Smithy shape ``com.amazonaws.batch#ServiceJobPreemptionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.integer
    import capo_batch.types.service_job_recent_preempted_attempt_list


class ServiceJobPreemptionSummary(TypedDict, closed=True):
    preempted_attempt_count: NotRequired["capo_batch.types.integer.Integer"]
    """<p>The total number of times the service job has been preempted.</p>"""
    recent_preempted_attempts: NotRequired[
        "capo_batch.types.service_job_recent_preempted_attempt_list.ServiceJobRecentPreemptedAttemptList"
    ]
    """<p>A list of the most recent preemption attempts for the service job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServiceJobPreemptionSummary:
    out: ServiceJobPreemptionSummary = {}  # type: ignore[typeddict-item]
    if data.get("preemptedAttemptCount") is not None:
        out["preempted_attempt_count"] = data["preemptedAttemptCount"]
    if data.get("recentPreemptedAttempts") is not None:
        import capo_batch.types.service_job_recent_preempted_attempt_list

        out["recent_preempted_attempts"] = (
            capo_batch.types.service_job_recent_preempted_attempt_list._deserialize_json(
                data["recentPreemptedAttempts"]
            )
        )
    return out
