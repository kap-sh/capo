"""Generated from Smithy shape ``com.amazonaws.datasync#CancelTaskExecutionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.task_execution_arn


class CancelTaskExecutionRequest(TypedDict, closed=True):
    task_execution_arn: "capo_datasync.types.task_execution_arn.TaskExecutionArn"
    """<p>The Amazon Resource Name (ARN) of the task execution to stop.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CancelTaskExecutionRequest) -> dict:
    out: dict = {}
    out["TaskExecutionArn"] = value["task_execution_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CancelTaskExecutionRequest) -> dict:
    out: dict = {}
    out["TaskExecutionArn"] = value["task_execution_arn"]
    return out
