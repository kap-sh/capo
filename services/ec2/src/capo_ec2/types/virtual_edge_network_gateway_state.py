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
def to_ec2_query_text(value: VirtualEdgeNetworkGatewayState) -> str:
    return value


def from_ec2_query_text(text: str) -> VirtualEdgeNetworkGatewayState:
    return cast(VirtualEdgeNetworkGatewayState, text)


def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayState, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayState:
    return from_ec2_query_text(el.text or "")
