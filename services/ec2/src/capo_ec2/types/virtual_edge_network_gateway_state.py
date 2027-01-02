"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkGatewayState: TypeAlias = Literal[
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
def _from_ec2_query_text(text: str) -> VirtualEdgeNetworkGatewayState:
    return cast(VirtualEdgeNetworkGatewayState, text)


def _deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayState:
    return _from_ec2_query_text(el.text or "")
