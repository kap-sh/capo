"""Generated from Smithy shape ``com.amazonaws.opensearch#DescribeOutboundConnectionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.next_token
    import capo_opensearch.types.outbound_connections


class DescribeOutboundConnectionsResponse(TypedDict, closed=True):
    connections: NotRequired[
        "capo_opensearch.types.outbound_connections.OutboundConnections"
    ]
    """<p>List of outbound connections that match the filter criteria.</p>"""
    next_token: NotRequired["capo_opensearch.types.next_token.NextToken"]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Send the request again using the returned token to retrieve the next page.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeOutboundConnectionsResponse:
    out: DescribeOutboundConnectionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Connections") is not None:
        import capo_opensearch.types.outbound_connections

        out["connections"] = (
            capo_opensearch.types.outbound_connections._deserialize_json(
                data["Connections"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
