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
def to_ec2_query_text(value: VirtualEdgeNetworkGatewayRouteFilteredReason) -> str:
    return value


def from_ec2_query_text(text: str) -> VirtualEdgeNetworkGatewayRouteFilteredReason:
    return cast(VirtualEdgeNetworkGatewayRouteFilteredReason, text)


def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteFilteredReason,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteFilteredReason:
    return from_ec2_query_text(el.text or "")
