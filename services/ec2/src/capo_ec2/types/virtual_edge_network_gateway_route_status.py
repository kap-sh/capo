"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkGatewayRouteStatus: TypeAlias = Literal[
    "active",
    "mismatch",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> VirtualEdgeNetworkGatewayRouteStatus:
    return cast(VirtualEdgeNetworkGatewayRouteStatus, text)


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteStatus:
    return from_ec2_query_text(el.text or "")
