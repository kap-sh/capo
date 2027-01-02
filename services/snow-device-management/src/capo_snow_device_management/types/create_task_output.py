"""Generated from Smithy shape ``com.amazonaws.snowdevicemanagement#CreateTaskOutput``."""

from typing_extensions import NotRequired, TypedDict


class CreateTaskOutput(TypedDict, closed=True):
    task_id: NotRequired["str"]
    """<p>The ID of the task that you created.</p>"""
    task_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the task that you created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateTaskOutput:
    out: CreateTaskOutput = {}  # type: ignore[typeddict-item]
    if data.get("taskId") is not None:
        out["task_id"] = data["taskId"]
    if data.get("taskArn") is not None:
        out["task_arn"] = data["taskArn"]
    return out
