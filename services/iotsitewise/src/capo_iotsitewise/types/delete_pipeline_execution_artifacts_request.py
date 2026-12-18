"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DeletePipelineExecutionArtifactsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.id
    import capo_iotsitewise.types.resource_name
    import capo_iotsitewise.types.workspace_name


class DeletePipelineExecutionArtifactsRequest(TypedDict, closed=True):
    workspace_name: "capo_iotsitewise.types.workspace_name.WorkspaceName"
    """<p>The name of the workspace.</p>"""
    pipeline_name: "capo_iotsitewise.types.resource_name.ResourceName"
    """<p>The name of the pipeline.</p>"""
    pipeline_execution_id: "capo_iotsitewise.types.id.ID"
    """<p>The unique identifier of the failed pipeline execution whose retained artifacts to delete.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeletePipelineExecutionArtifactsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeletePipelineExecutionArtifactsRequest:
    out: DeletePipelineExecutionArtifactsRequest = {}  # type: ignore[typeddict-item]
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
    return out
