"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectRoute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.sse_connect_route_destination_list
    import capo_networkmanager.types.sse_connect_route_source


class SseConnectRoute(TypedDict, closed=True):
    destination_cidr_block: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The destination CIDR block of the route.</p>"""
    destinations: NotRequired[
        "capo_networkmanager.types.sse_connect_route_destination_list.SseConnectRouteDestinationList"
    ]
    """<p>The destinations of the route.</p>"""
    source: NotRequired[
        "capo_networkmanager.types.sse_connect_route_source.SseConnectRouteSource"
    ]
    """<p>The source of the traffic that this route applies to. Valid values:</p> <ul> <li> <p> <code>SSE</code> – Traffic that the SSE connect receives from the SSE provider.</p> </li> <li> <p> <code>ATTACHED_NETWORK</code> – Traffic that the SSE connect receives from an attached transit gateway or core network.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectRoute) -> dict:
    out: dict = {}
    if "destination_cidr_block" in value:
        out["DestinationCidrBlock"] = value["destination_cidr_block"]
    if "destinations" in value:
        import capo_networkmanager.types.sse_connect_route_destination_list

        out["Destinations"] = (
            capo_networkmanager.types.sse_connect_route_destination_list.serialize_json(
                value["destinations"]
            )
        )
    if "source" in value:
        import capo_networkmanager.types.sse_connect_route_source

        out["Source"] = (
            capo_networkmanager.types.sse_connect_route_source.serialize_json(
                value["source"]
            )
        )
    return out


def deserialize_json(data: dict) -> SseConnectRoute:
    out: SseConnectRoute = {}  # type: ignore[typeddict-item]
    if data.get("DestinationCidrBlock") is not None:
        out["destination_cidr_block"] = data["DestinationCidrBlock"]
    if data.get("Destinations") is not None:
        import capo_networkmanager.types.sse_connect_route_destination_list

        out["destinations"] = (
            capo_networkmanager.types.sse_connect_route_destination_list.deserialize_json(
                data["Destinations"]
            )
        )
    if data.get("Source") is not None:
        import capo_networkmanager.types.sse_connect_route_source

        out["source"] = (
            capo_networkmanager.types.sse_connect_route_source.deserialize_json(
                data["Source"]
            )
        )
    return out
