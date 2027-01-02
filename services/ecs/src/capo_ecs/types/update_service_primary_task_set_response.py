"""Generated from Smithy shape ``com.amazonaws.ecs#UpdateServicePrimaryTaskSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.task_set


class UpdateServicePrimaryTaskSetResponse(TypedDict, closed=True):
    task_set: NotRequired["capo_ecs.types.task_set.TaskSet"]
    """<p>The details about the task set.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateServicePrimaryTaskSetResponse:
    out: UpdateServicePrimaryTaskSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("taskSet") is not None:
        import capo_ecs.types.task_set

        out["task_set"] = capo_ecs.types.task_set._deserialize_aws_json_1_1(
            data["taskSet"]
        )
    return out
