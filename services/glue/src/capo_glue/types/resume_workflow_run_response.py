"""Generated from Smithy shape ``com.amazonaws.glue#ResumeWorkflowRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.id_string
    import capo_glue.types.node_id_list


class ResumeWorkflowRunResponse(TypedDict, closed=True):
    run_id: NotRequired["capo_glue.types.id_string.IdString"]
    """<p>The new ID assigned to the resumed workflow run. Each resume of a workflow run will have a new run ID.</p>"""
    node_ids: NotRequired["capo_glue.types.node_id_list.NodeIdList"]
    """<p>A list of the node IDs for the nodes that were actually restarted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResumeWorkflowRunResponse:
    out: ResumeWorkflowRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("RunId") is not None:
        out["run_id"] = data["RunId"]
    if data.get("NodeIds") is not None:
        import capo_glue.types.node_id_list

        out["node_ids"] = capo_glue.types.node_id_list._deserialize_aws_json_1_1(
            data["NodeIds"]
        )
    return out
