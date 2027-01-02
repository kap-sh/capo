"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkGatewayRouteStatus: TypeAlias = Literal[
    "active",
    "mismatch",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VirtualEdgeNetworkGatewayRouteStatus:
    return cast(VirtualEdgeNetworkGatewayRouteStatus, text)


def _deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteStatus:
    return _from_ec2_query_text(el.text or "")
