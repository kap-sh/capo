"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteFilteredReason``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkGatewayRouteFilteredReason: TypeAlias = Literal[
    "route-propagation-disabled",
    "prefix-not-allowed",
    "bogon-or-martian",
    "prefix-length-exceeded",
    "prefix-limit-exceeded",
    "transit-violation",
    "dampened",
    "another-route-preferred",
    "private-prefix-requires-community",
    "invalid-prepend-value",
    "invalid-scope-community-value",
    "internal-error",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VirtualEdgeNetworkGatewayRouteFilteredReason:
    return cast(VirtualEdgeNetworkGatewayRouteFilteredReason, text)


def _deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteFilteredReason:
    return _from_ec2_query_text(el.text or "")
