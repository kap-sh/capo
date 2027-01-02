"""Generated from Smithy shape ``com.amazonaws.batch#JobStateTimeLimitAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.integer
    import capo_batch.types.job_state_time_limit_actions_action
    import capo_batch.types.job_state_time_limit_actions_state
    import capo_batch.types.string


class JobStateTimeLimitAction(TypedDict, closed=True):
    reason: NotRequired["capo_batch.types.string.String"]
    """<p>The reason to log for the action being taken.</p>"""
    state: NotRequired[
        "capo_batch.types.job_state_time_limit_actions_state.JobStateTimeLimitActionsState"
    ]
    """<p>The state of the job needed to trigger the action. The only supported value is <code>RUNNABLE</code>.</p>"""
    max_time_seconds: NotRequired["capo_batch.types.integer.Integer"]
    """<p>The approximate amount of time, in seconds, that must pass with the job in the specified state before the action is taken. The minimum value is 600 (10 minutes) and the maximum value is 86,400 (24 hours).</p>"""
    action: NotRequired[
        "capo_batch.types.job_state_time_limit_actions_action.JobStateTimeLimitActionsAction"
    ]
    """<p>The action to take when a job is at the head of the job queue in the specified state for the specified period of time. For job queues connected to a <code>ECS</code>, <code>FARGATE</code> or <code>EKS</code> compute environment, the only supported value is <code>CANCEL</code>, which will cancel the job. For job queues connected to a <code>SAGEMAKER_TRAINING</code> service environment, the only supported value is <code>TERMINATE</code>, which will terminate the job.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: JobStateTimeLimitAction) -> dict:
    out: dict = {}
    if "reason" in value:
        out["reason"] = value["reason"]
    if "state" in value:
        import capo_batch.types.job_state_time_limit_actions_state

        out["state"] = (
            capo_batch.types.job_state_time_limit_actions_state._serialize_json(
                value["state"]
            )
        )
    if "max_time_seconds" in value:
        out["maxTimeSeconds"] = value["max_time_seconds"]
    if "action" in value:
        import capo_batch.types.job_state_time_limit_actions_action

        out["action"] = (
            capo_batch.types.job_state_time_limit_actions_action._serialize_json(
                value["action"]
            )
        )
    return out


def _deserialize_json(data: dict) -> JobStateTimeLimitAction:
    out: JobStateTimeLimitAction = {}  # type: ignore[typeddict-item]
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    if data.get("state") is not None:
        import capo_batch.types.job_state_time_limit_actions_state

        out["state"] = (
            capo_batch.types.job_state_time_limit_actions_state._deserialize_json(
                data["state"]
            )
        )
    if data.get("maxTimeSeconds") is not None:
        out["max_time_seconds"] = data["maxTimeSeconds"]
    if data.get("action") is not None:
        import capo_batch.types.job_state_time_limit_actions_action

        out["action"] = (
            capo_batch.types.job_state_time_limit_actions_action._deserialize_json(
                data["action"]
            )
        )
    return out
