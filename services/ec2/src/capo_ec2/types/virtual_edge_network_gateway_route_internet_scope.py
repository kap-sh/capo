"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteInternetScope``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkGatewayRouteInternetScope: TypeAlias = Literal["city",]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> VirtualEdgeNetworkGatewayRouteInternetScope:
    return cast(VirtualEdgeNetworkGatewayRouteInternetScope, text)


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteInternetScope:
    return from_ec2_query_text(el.text or "")
