"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteTargetType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkGatewayRouteTargetType: TypeAlias = Literal[
    "blackhole",
    "internet",
    "subnet",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: VirtualEdgeNetworkGatewayRouteTargetType) -> str:
    return value


def from_ec2_query_text(text: str) -> VirtualEdgeNetworkGatewayRouteTargetType:
    return cast(VirtualEdgeNetworkGatewayRouteTargetType, text)


def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteTargetType,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteTargetType:
    return from_ec2_query_text(el.text or "")
