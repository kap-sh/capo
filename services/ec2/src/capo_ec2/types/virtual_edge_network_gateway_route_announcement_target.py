"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteAnnouncementTarget``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkGatewayRouteAnnouncementTarget: TypeAlias = Literal[
    "local",
    "aws-global-network",
    "internet",
]


# --- ec2Query ser/de ---
def to_ec2_query_text(value: VirtualEdgeNetworkGatewayRouteAnnouncementTarget) -> str:
    return value


def from_ec2_query_text(text: str) -> VirtualEdgeNetworkGatewayRouteAnnouncementTarget:
    return cast(VirtualEdgeNetworkGatewayRouteAnnouncementTarget, text)


def serialize_ec2_query(
    value: VirtualEdgeNetworkGatewayRouteAnnouncementTarget,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, to_ec2_query_text(value)))


def deserialize_ec2_query(
    el: Element,
) -> VirtualEdgeNetworkGatewayRouteAnnouncementTarget:
    return from_ec2_query_text(el.text or "")
