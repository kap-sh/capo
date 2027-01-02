"""Generated from Smithy shape ``com.amazonaws.batch#AttemptDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.attempt_container_detail
    import capo_batch.types.list_attempt_ecs_task_details
    import capo_batch.types.long
    import capo_batch.types.string


class AttemptDetail(TypedDict, closed=True):
    container: NotRequired[
        "capo_batch.types.attempt_container_detail.AttemptContainerDetail"
    ]
    """<p>The details for the container in this job attempt.</p>"""
    started_at: NotRequired["capo_batch.types.long.Long"]
    """<p>The Unix timestamp (in milliseconds) for when the attempt was started (when the attempt transitioned from the <code>STARTING</code> state to the <code>RUNNING</code> state).</p>"""
    stopped_at: NotRequired["capo_batch.types.long.Long"]
    """<p>The Unix timestamp (in milliseconds) for when the attempt was stopped (when the attempt transitioned from the <code>RUNNING</code> state to a terminal state, such as <code>SUCCEEDED</code> or <code>FAILED</code>).</p>"""
    status_reason: NotRequired["capo_batch.types.string.String"]
    """<p>A short, human-readable string to provide additional details for the current status of the job attempt.</p>"""
    task_properties: NotRequired[
        "capo_batch.types.list_attempt_ecs_task_details.ListAttemptEcsTaskDetails"
    ]
    """<p>The properties for a task definition that describes the container and volume definitions of an Amazon ECS task.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AttemptDetail:
    out: AttemptDetail = {}  # type: ignore[typeddict-item]
    if data.get("container") is not None:
        import capo_batch.types.attempt_container_detail

        out["container"] = capo_batch.types.attempt_container_detail._deserialize_json(
            data["container"]
        )
    if data.get("startedAt") is not None:
        out["started_at"] = data["startedAt"]
    if data.get("stoppedAt") is not None:
        out["stopped_at"] = data["stoppedAt"]
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("taskProperties") is not None:
        import capo_batch.types.list_attempt_ecs_task_details

        out["task_properties"] = (
            capo_batch.types.list_attempt_ecs_task_details._deserialize_json(
                data["taskProperties"]
            )
        )
    return out
