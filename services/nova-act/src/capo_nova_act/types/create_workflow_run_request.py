"""Generated from Smithy shape ``com.amazonaws.novaact#CreateWorkflowRunRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_nova_act.types.client_info
    import capo_nova_act.types.client_token
    import capo_nova_act.types.cloud_watch_log_group_name
    import capo_nova_act.types.model_id
    import capo_nova_act.types.workflow_definition_name


class CreateWorkflowRunRequest(TypedDict, closed=True):
    workflow_definition_name: (
        "capo_nova_act.types.workflow_definition_name.WorkflowDefinitionName"
    )
    """<p>The name of the workflow definition to execute.</p>"""
    model_id: "capo_nova_act.types.model_id.ModelId"
    """<p>The ID of the AI model to use for workflow execution.</p>"""
    client_token: NotRequired["capo_nova_act.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    log_group_name: NotRequired[
        "capo_nova_act.types.cloud_watch_log_group_name.CloudWatchLogGroupName"
    ]
    """<p>The CloudWatch log group name for storing workflow execution logs.</p>"""
    client_info: "capo_nova_act.types.client_info.ClientInfo"
    """<p>Information about the client making the request, including compatibility version and SDK version.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateWorkflowRunRequest) -> dict:
    out: dict = {}
    out["modelId"] = value["model_id"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "log_group_name" in value:
        out["logGroupName"] = value["log_group_name"]
    import capo_nova_act.types.client_info

    out["clientInfo"] = capo_nova_act.types.client_info._serialize_json(
        value["client_info"]
    )
    return out
