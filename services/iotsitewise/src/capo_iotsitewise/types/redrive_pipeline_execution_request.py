"""Generated from Smithy shape ``com.amazonaws.iotsitewise#RedrivePipelineExecutionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.client_token
    import capo_iotsitewise.types.id
    import capo_iotsitewise.types.redrive_compute_node_name_list
    import capo_iotsitewise.types.resource_name
    import capo_iotsitewise.types.workspace_name


class RedrivePipelineExecutionRequest(TypedDict, closed=True):
    workspace_name: "capo_iotsitewise.types.workspace_name.WorkspaceName"
    """<p>The name of the workspace.</p>"""
    pipeline_name: "capo_iotsitewise.types.resource_name.ResourceName"
    """<p>The name of the pipeline.</p>"""
    pipeline_execution_id: "capo_iotsitewise.types.id.ID"
    """<p>The unique identifier of the pipeline execution to re-drive.</p>"""
    compute_node_names: NotRequired[
        "capo_iotsitewise.types.redrive_compute_node_name_list.RedriveComputeNodeNameList"
    ]
    """<p>The names of the failed compute nodes to re-run. When omitted, every compute node that is FAILED at the time of the call is re-run.</p>"""
    client_token: NotRequired["capo_iotsitewise.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token, the server returns the cached result from the original successful request without performing the operation again.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RedrivePipelineExecutionRequest) -> dict:
    out: dict = {}
    if "compute_node_names" in value:
        import capo_iotsitewise.types.redrive_compute_node_name_list

        out["computeNodeNames"] = (
            capo_iotsitewise.types.redrive_compute_node_name_list.serialize_json(
                value["compute_node_names"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> RedrivePipelineExecutionRequest:
    out: RedrivePipelineExecutionRequest = {}  # type: ignore[typeddict-item]
    if data.get("workspaceName") is not None:
        out["workspace_name"] = data["workspaceName"]
    else:
        out["workspace_name"] = ""
    if data.get("pipelineName") is not None:
        out["pipeline_name"] = data["pipelineName"]
    else:
        out["pipeline_name"] = ""
    if data.get("pipelineExecutionId") is not None:
        out["pipeline_execution_id"] = data["pipelineExecutionId"]
    else:
        out["pipeline_execution_id"] = ""
    if data.get("computeNodeNames") is not None:
        import capo_iotsitewise.types.redrive_compute_node_name_list

        out["compute_node_names"] = (
            capo_iotsitewise.types.redrive_compute_node_name_list.deserialize_json(
                data["computeNodeNames"]
            )
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out
