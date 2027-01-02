"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteTableState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkGatewayRouteTableState: TypeAlias = Literal[
    "create-in-progress",
    "create-complete",
    "create-failed",
    "update-in-progress",
    "update-complete",
    "update-failed",
    "delete-in-progress",
    "delete-complete",
    "delete-failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VirtualEdgeNetworkGatewayRouteTableState:
    return cast(VirtualEdgeNetworkGatewayRouteTableState, text)


def _deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteTableState:
    return _from_ec2_query_text(el.text or "")
