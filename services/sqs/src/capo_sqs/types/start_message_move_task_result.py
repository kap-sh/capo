"""Generated from Smithy shape ``com.amazonaws.sqs#StartMessageMoveTaskResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sqs.types.string


class StartMessageMoveTaskResult(TypedDict, closed=True):
    task_handle: NotRequired["capo_sqs.types.string.String"]
    """<p>An identifier associated with a message movement task. You can use this identifier to cancel a specified message movement task using the <code>CancelMessageMoveTask</code> action.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> StartMessageMoveTaskResult:
    out: StartMessageMoveTaskResult = {}  # type: ignore[typeddict-item]
    if data.get("TaskHandle") is not None:
        out["task_handle"] = data["TaskHandle"]
    return out
