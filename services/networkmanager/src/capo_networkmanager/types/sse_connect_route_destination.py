"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectRouteDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.sse_route_core_network_destination
    import capo_networkmanager.types.sse_route_sse_destination
    import capo_networkmanager.types.sse_route_transit_gateway_destination


class SseConnectRouteDestination(TypedDict, closed=True):
    sse_destination: NotRequired[
        "capo_networkmanager.types.sse_route_sse_destination.SseRouteSseDestination"
    ]
    """<p>The SSE provider destination, if the route points to the SSE provider.</p>"""
    transit_gateway_destination: NotRequired[
        "capo_networkmanager.types.sse_route_transit_gateway_destination.SseRouteTransitGatewayDestination"
    ]
    """<p>The transit gateway destination, if the route points to an SSE connect transit gateway attachment.</p>"""
    core_network_destination: NotRequired[
        "capo_networkmanager.types.sse_route_core_network_destination.SseRouteCoreNetworkDestination"
    ]
    """<p>The core network destination, if the route points to an SSE connect core network attachment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SseConnectRouteDestination) -> dict:
    out: dict = {}
    if "sse_destination" in value:
        import capo_networkmanager.types.sse_route_sse_destination

        out["SseDestination"] = (
            capo_networkmanager.types.sse_route_sse_destination.serialize_json(
                value["sse_destination"]
            )
        )
    if "transit_gateway_destination" in value:
        import capo_networkmanager.types.sse_route_transit_gateway_destination

        out["TransitGatewayDestination"] = (
            capo_networkmanager.types.sse_route_transit_gateway_destination.serialize_json(
                value["transit_gateway_destination"]
            )
        )
    if "core_network_destination" in value:
        import capo_networkmanager.types.sse_route_core_network_destination

        out["CoreNetworkDestination"] = (
            capo_networkmanager.types.sse_route_core_network_destination.serialize_json(
                value["core_network_destination"]
            )
        )
    return out


def deserialize_json(data: dict) -> SseConnectRouteDestination:
    out: SseConnectRouteDestination = {}  # type: ignore[typeddict-item]
    if data.get("SseDestination") is not None:
        import capo_networkmanager.types.sse_route_sse_destination

        out["sse_destination"] = (
            capo_networkmanager.types.sse_route_sse_destination.deserialize_json(
                data["SseDestination"]
            )
        )
    if data.get("TransitGatewayDestination") is not None:
        import capo_networkmanager.types.sse_route_transit_gateway_destination

        out["transit_gateway_destination"] = (
            capo_networkmanager.types.sse_route_transit_gateway_destination.deserialize_json(
                data["TransitGatewayDestination"]
            )
        )
    if data.get("CoreNetworkDestination") is not None:
        import capo_networkmanager.types.sse_route_core_network_destination

        out["core_network_destination"] = (
            capo_networkmanager.types.sse_route_core_network_destination.deserialize_json(
                data["CoreNetworkDestination"]
            )
        )
    return out
