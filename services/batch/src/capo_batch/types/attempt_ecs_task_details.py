"""Generated from Smithy shape ``com.amazonaws.batch#AttemptEcsTaskDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_batch.types.list_attempt_task_container_details
    import capo_batch.types.string


class AttemptEcsTaskDetails(TypedDict, closed=True):
    container_instance_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the container instance that hosts the task.</p>"""
    task_arn: NotRequired["capo_batch.types.string.String"]
    """<p>The ARN of the Amazon ECS task.</p>"""
    containers: NotRequired[
        "capo_batch.types.list_attempt_task_container_details.ListAttemptTaskContainerDetails"
    ]
    """<p>A list of containers that are included in the <code>taskProperties</code> list.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AttemptEcsTaskDetails:
    out: AttemptEcsTaskDetails = {}  # type: ignore[typeddict-item]
    if data.get("containerInstanceArn") is not None:
        out["container_instance_arn"] = data["containerInstanceArn"]
    if data.get("taskArn") is not None:
        out["task_arn"] = data["taskArn"]
    if data.get("containers") is not None:
        import capo_batch.types.list_attempt_task_container_details

        out["containers"] = (
            capo_batch.types.list_attempt_task_container_details._deserialize_json(
                data["containers"]
            )
        )
    return out
