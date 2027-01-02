"""Generated from Smithy shape ``com.amazonaws.datasync#UpdateTaskExecutionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.options
    import capo_datasync.types.task_execution_arn


class UpdateTaskExecutionRequest(TypedDict, closed=True):
    task_execution_arn: "capo_datasync.types.task_execution_arn.TaskExecutionArn"
    """<p>Specifies the Amazon Resource Name (ARN) of the task execution that you're updating.</p>"""
    options: "capo_datasync.types.options.Options"


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateTaskExecutionRequest) -> dict:
    out: dict = {}
    out["TaskExecutionArn"] = value["task_execution_arn"]
    import capo_datasync.types.options

    out["Options"] = capo_datasync.types.options._serialize_aws_json_1_1(
        value["options"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateTaskExecutionRequest) -> dict:
    out: dict = {}
    out["TaskExecutionArn"] = value["task_execution_arn"]
    import capo_datasync.types.options

    out["Options"] = capo_datasync.types.options._serialize_cbor(value["options"])
    return out
