"""Generated from Smithy shape ``com.amazonaws.mwaaserverless#GetTaskInstanceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mwaa_serverless.types.id_string
    import capo_mwaa_serverless.types.workflow_arn


class GetTaskInstanceRequest(TypedDict, closed=True):
    workflow_arn: "capo_mwaa_serverless.types.workflow_arn.WorkflowArn"
    """<p>The Amazon Resource Name (ARN) of the workflow that contains the task instance.</p>"""
    task_instance_id: "capo_mwaa_serverless.types.id_string.IdString"
    """<p>The unique identifier of the task instance to retrieve.</p>"""
    run_id: "capo_mwaa_serverless.types.id_string.IdString"
    """<p>The unique identifier of the workflow run that contains the task instance.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetTaskInstanceRequest) -> dict:
    out: dict = {}
    out["WorkflowArn"] = value["workflow_arn"]
    out["TaskInstanceId"] = value["task_instance_id"]
    out["RunId"] = value["run_id"]
    return out
