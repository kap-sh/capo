"""Generated from Smithy shape ``com.amazonaws.datasync#DeleteTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.task_arn


class DeleteTaskRequest(TypedDict, closed=True):
    task_arn: "capo_datasync.types.task_arn.TaskArn"
    """<p>Specifies the Amazon Resource Name (ARN) of the task that you want to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteTaskRequest) -> dict:
    out: dict = {}
    out["TaskArn"] = value["task_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteTaskRequest) -> dict:
    out: dict = {}
    out["TaskArn"] = value["task_arn"]
    return out
