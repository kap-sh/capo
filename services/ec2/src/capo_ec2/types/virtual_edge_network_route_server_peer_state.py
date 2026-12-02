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
def to_ec2_query_text(value: VirtualEdgeNetworkRouteServerPeerState) -> str:
    return value


def from_ec2_query_text(text: str) -> VirtualEdgeNetworkRouteServerPeerState:
    return cast(VirtualEdgeNetworkRouteServerPeerState, text)


def serialize_ec2_query(
    value: VirtualEdgeNetworkRouteServerPeerState,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkRouteServerPeerState:
    return from_ec2_query_text(el.text or "")
