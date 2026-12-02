"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetSseConnectRoutesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.next_token
    import capo_networkmanager.types.sse_connect_route_list


class GetSseConnectRoutesResponse(TypedDict, closed=True):
    routes: "capo_networkmanager.types.sse_connect_route_list.SseConnectRouteList"
    """<p>The routes.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetSseConnectRoutesResponse) -> dict:
    out: dict = {}
    import capo_networkmanager.types.sse_connect_route_list

    out["Routes"] = capo_networkmanager.types.sse_connect_route_list.serialize_json(
        value["routes"]
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> GetSseConnectRoutesResponse:
    out: GetSseConnectRoutesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Routes") is not None:
        import capo_networkmanager.types.sse_connect_route_list

        out["routes"] = (
            capo_networkmanager.types.sse_connect_route_list.deserialize_json(
                data["Routes"]
            )
        )
    else:
        out["routes"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
