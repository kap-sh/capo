"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteOrigin``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkGatewayRouteOrigin: TypeAlias = Literal[
    "create-virtual-edge-network-gateway-route",
    "route-server-peer-endpoint-1",
    "route-server-peer-endpoint-2",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: VirtualEdgeNetworkGatewayRouteOrigin) -> str:
    return value


def from_ec2_query_text(text: str) -> VirtualEdgeNetworkGatewayRouteOrigin:
    return cast(VirtualEdgeNetworkGatewayRouteOrigin, text)


def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteOrigin,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteOrigin:
    return from_ec2_query_text(el.text or "")
