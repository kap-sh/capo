"""Generated from Smithy shape ``com.amazonaws.fsx#CancelDataRepositoryTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.task_id


class CancelDataRepositoryTaskRequest(TypedDict, closed=True):
    task_id: NotRequired["capo_fsx.types.task_id.TaskId"]
    """<p>Specifies the data repository task to cancel.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CancelDataRepositoryTaskRequest) -> dict:
    out: dict = {}
    if "task_id" in value:
        out["TaskId"] = value["task_id"]
    return out
