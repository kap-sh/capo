"""Generated from Smithy shape ``com.amazonaws.glue#CreateScriptRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.dag_edges
    import capo_glue.types.dag_nodes
    import capo_glue.types.language


class CreateScriptRequest(TypedDict, closed=True):
    dag_nodes: NotRequired["capo_glue.types.dag_nodes.DagNodes"]
    """<p>A list of the nodes in the DAG.</p>"""
    dag_edges: NotRequired["capo_glue.types.dag_edges.DagEdges"]
    """<p>A list of the edges in the DAG.</p>"""
    language: NotRequired["capo_glue.types.language.Language"]
    """<p>The programming language of the resulting code from the DAG.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateScriptRequest) -> dict:
    out: dict = {}
    if "dag_nodes" in value:
        import capo_glue.types.dag_nodes

        out["DagNodes"] = capo_glue.types.dag_nodes._serialize_aws_json_1_1(
            value["dag_nodes"]
        )
    if "dag_edges" in value:
        import capo_glue.types.dag_edges

        out["DagEdges"] = capo_glue.types.dag_edges._serialize_aws_json_1_1(
            value["dag_edges"]
        )
    if "language" in value:
        import capo_glue.types.language

        out["Language"] = capo_glue.types.language._serialize_aws_json_1_1(
            value["language"]
        )
    return out
