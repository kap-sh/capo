"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteInternetScope``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkGatewayRouteInternetScope: TypeAlias = Literal["city",]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: VirtualEdgeNetworkGatewayRouteInternetScope) -> str:
    return value


def from_ec2_query_text(text: str) -> VirtualEdgeNetworkGatewayRouteInternetScope:
    return cast(VirtualEdgeNetworkGatewayRouteInternetScope, text)


def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteInternetScope,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteInternetScope:
    return from_ec2_query_text(el.text or "")
