"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayAllowedAdvertisementState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkGatewayAllowedAdvertisementState: TypeAlias = Literal[
    "create-in-progress",
    "create-complete",
    "create-failed",
    "delete-in-progress",
    "delete-complete",
    "delete-failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(
    text: str,
) -> VirtualEdgeNetworkGatewayAllowedAdvertisementState:
    return cast(VirtualEdgeNetworkGatewayAllowedAdvertisementState, text)


def _deserialize_ec2_query(
    el: Element,
) -> VirtualEdgeNetworkGatewayAllowedAdvertisementState:
    return _from_ec2_query_text(el.text or "")
