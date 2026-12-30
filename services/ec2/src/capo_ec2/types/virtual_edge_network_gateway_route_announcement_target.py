"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteAnnouncementTarget``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkGatewayRouteAnnouncementTarget: TypeAlias = Literal[
    "local",
    "aws-global-network",
    "internet",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> VirtualEdgeNetworkGatewayRouteAnnouncementTarget:
    return cast(VirtualEdgeNetworkGatewayRouteAnnouncementTarget, text)


def deserialize_ec2_query(
    el: Element,
) -> VirtualEdgeNetworkGatewayRouteAnnouncementTarget:
    return from_ec2_query_text(el.text or "")
