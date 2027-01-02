"""Generated from Smithy shape ``com.amazonaws.glue#WorkflowGraph``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.edge_list
    import capo_glue.types.node_list


class WorkflowGraph(TypedDict, closed=True):
    nodes: NotRequired["capo_glue.types.node_list.NodeList"]
    """<p>A list of the the Glue components belong to the workflow represented as nodes.</p>"""
    edges: NotRequired["capo_glue.types.edge_list.EdgeList"]
    """<p>A list of all the directed connections between the nodes belonging to the workflow.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> WorkflowGraph:
    out: WorkflowGraph = {}  # type: ignore[typeddict-item]
    if data.get("Nodes") is not None:
        import capo_glue.types.node_list

        out["nodes"] = capo_glue.types.node_list._deserialize_aws_json_1_1(
            data["Nodes"]
        )
    if data.get("Edges") is not None:
        import capo_glue.types.edge_list

        out["edges"] = capo_glue.types.edge_list._deserialize_aws_json_1_1(
            data["Edges"]
        )
    return out
