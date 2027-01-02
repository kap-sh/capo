"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ListRequesterGatewaysResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rtbfabric.types.gateway_id_list


class ListRequesterGatewaysResponse(TypedDict, closed=True):
    gateway_ids: NotRequired["capo_rtbfabric.types.gateway_id_list.GatewayIdList"]
    """<p>The unique identifier of the gateways.</p>"""
    next_token: NotRequired["str"]
    """<p>If <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. Using an expired pagination token will return an <i>HTTP 400 InvalidToken error</i>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRequesterGatewaysResponse:
    out: ListRequesterGatewaysResponse = {}  # type: ignore[typeddict-item]
    if data.get("gatewayIds") is not None:
        import capo_rtbfabric.types.gateway_id_list

        out["gateway_ids"] = capo_rtbfabric.types.gateway_id_list._deserialize_json(
            data["gatewayIds"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
