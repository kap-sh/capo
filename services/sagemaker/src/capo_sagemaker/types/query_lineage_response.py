"""Generated from Smithy shape ``com.amazonaws.sagemaker#QueryLineageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.edges
    import capo_sagemaker.types.string8192
    import capo_sagemaker.types.vertices


class QueryLineageResponse(TypedDict, closed=True):
    vertices: NotRequired["capo_sagemaker.types.vertices.Vertices"]
    """<p>A list of vertices connected to the start entity(ies) in the lineage graph.</p>"""
    edges: NotRequired["capo_sagemaker.types.edges.Edges"]
    """<p>A list of edges that connect vertices in the response.</p>"""
    next_token: NotRequired["capo_sagemaker.types.string8192.String8192"]
    """<p>Limits the number of vertices in the response. Use the <code>NextToken</code> in a response to to retrieve the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> QueryLineageResponse:
    out: QueryLineageResponse = {}  # type: ignore[typeddict-item]
    if data.get("Vertices") is not None:
        import capo_sagemaker.types.vertices

        out["vertices"] = capo_sagemaker.types.vertices._deserialize_aws_json_1_1(
            data["Vertices"]
        )
    if data.get("Edges") is not None:
        import capo_sagemaker.types.edges

        out["edges"] = capo_sagemaker.types.edges._deserialize_aws_json_1_1(
            data["Edges"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
