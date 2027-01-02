"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkRouteServerPeerState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkRouteServerPeerState: TypeAlias = Literal[
    "create-in-progress",
    "create-complete",
    "create-failed",
    "delete-in-progress",
    "delete-complete",
    "delete-failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VirtualEdgeNetworkRouteServerPeerState:
    return cast(VirtualEdgeNetworkRouteServerPeerState, text)


def _deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkRouteServerPeerState:
    return _from_ec2_query_text(el.text or "")
