"""Generated from Smithy shape ``com.amazonaws.ecs#ServiceCurrentRevisionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.integer
    import capo_ecs.types.string


class ServiceCurrentRevisionSummary(TypedDict, closed=True):
    arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The ARN of the current service revision.</p>"""
    requested_task_count: "capo_ecs.types.integer.Integer"
    """<p>The number of requested tasks in the current service revision</p>"""
    running_task_count: "capo_ecs.types.integer.Integer"
    """<p>The number of running tasks of the current service revision</p>"""
    pending_task_count: "capo_ecs.types.integer.Integer"
    """<p>The number of pending tasks in the current service revision</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ServiceCurrentRevisionSummary:
    out: ServiceCurrentRevisionSummary = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("requestedTaskCount") is not None:
        out["requested_task_count"] = data["requestedTaskCount"]
    else:
        out["requested_task_count"] = 0
    if data.get("runningTaskCount") is not None:
        out["running_task_count"] = data["runningTaskCount"]
    else:
        out["running_task_count"] = 0
    if data.get("pendingTaskCount") is not None:
        out["pending_task_count"] = data["pendingTaskCount"]
    else:
        out["pending_task_count"] = 0
    return out
