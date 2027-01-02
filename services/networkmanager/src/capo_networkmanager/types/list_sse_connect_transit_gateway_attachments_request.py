"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListSseConnectTransitGatewayAttachmentsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.max_results
    import capo_networkmanager.types.next_token
    import capo_networkmanager.types.sse_connect_id


class ListSseConnectTransitGatewayAttachmentsRequest(TypedDict, closed=True):
    sse_connect_id: NotRequired["capo_networkmanager.types.sse_connect_id.SseConnectId"]
    """<p>The ID of an SSE connect. If you specify this parameter, only the attachments of this SSE connect are returned.</p>"""
    max_results: NotRequired["capo_networkmanager.types.max_results.MaxResults"]
    """<p>The maximum number of results to return.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListSseConnectTransitGatewayAttachmentsRequest) -> dict:
    out: dict = {}
    return out
