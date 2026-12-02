"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteReachabilityScope``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkGatewayRouteReachabilityScope: TypeAlias = Literal[
    "internet",
    "aws-global-network",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: VirtualEdgeNetworkGatewayRouteReachabilityScope) -> str:
    return value


def from_ec2_query_text(text: str) -> VirtualEdgeNetworkGatewayRouteReachabilityScope:
    return cast(VirtualEdgeNetworkGatewayRouteReachabilityScope, text)


def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteReachabilityScope,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(
    el: Element,
) -> VirtualEdgeNetworkGatewayRouteReachabilityScope:
    return from_ec2_query_text(el.text or "")
