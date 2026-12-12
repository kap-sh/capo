"""Generated from Smithy shape ``com.amazonaws.iotsitewise#RedrivePipelineExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.id
    import capo_iotsitewise.types.redrive_compute_node_name_list


class RedrivePipelineExecutionResponse(TypedDict, closed=True):
    pipeline_execution_id: "capo_iotsitewise.types.id.ID"
    """<p>The unique identifier of the pipeline execution that was re-driven.</p>"""
    compute_node_names: "capo_iotsitewise.types.redrive_compute_node_name_list.RedriveComputeNodeNameList"
    """<p>The names of the compute nodes accepted for re-drive: the compute nodes that were FAILED at the time of the call.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RedrivePipelineExecutionResponse) -> dict:
    out: dict = {}
    out["pipelineExecutionId"] = value["pipeline_execution_id"]
    import capo_iotsitewise.types.redrive_compute_node_name_list

    out["computeNodeNames"] = (
        capo_iotsitewise.types.redrive_compute_node_name_list.serialize_json(
            value["compute_node_names"]
        )
    )
    return out


def deserialize_json(data: dict) -> RedrivePipelineExecutionResponse:
    out: RedrivePipelineExecutionResponse = {}  # type: ignore[typeddict-item]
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
    else:
        out["compute_node_names"] = []
    return out
