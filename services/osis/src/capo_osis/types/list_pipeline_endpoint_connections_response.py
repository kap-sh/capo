"""Generated from Smithy shape ``com.amazonaws.osis#ListPipelineEndpointConnectionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.next_token
    import capo_osis.types.pipeline_endpoint_connections_summary_list


class ListPipelineEndpointConnectionsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_osis.types.next_token.NextToken"]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page.</p>"""
    pipeline_endpoint_connections: NotRequired[
        "capo_osis.types.pipeline_endpoint_connections_summary_list.PipelineEndpointConnectionsSummaryList"
    ]
    """<p>A list of pipeline endpoint connections.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPipelineEndpointConnectionsResponse:
    out: ListPipelineEndpointConnectionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("PipelineEndpointConnections") is not None:
        import capo_osis.types.pipeline_endpoint_connections_summary_list

        out["pipeline_endpoint_connections"] = (
            capo_osis.types.pipeline_endpoint_connections_summary_list._deserialize_json(
                data["PipelineEndpointConnections"]
            )
        )
    return out
