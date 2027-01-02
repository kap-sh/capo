"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkRouteServerPeerLivenessDetection``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkRouteServerPeerLivenessDetection: TypeAlias = Literal[
    "bgp-keepalive",
    "bfd",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(
    value: VirtualEdgeNetworkRouteServerPeerLivenessDetection,
) -> str:
    return value


def _from_ec2_query_text(
    text: str,
) -> VirtualEdgeNetworkRouteServerPeerLivenessDetection:
    return cast(VirtualEdgeNetworkRouteServerPeerLivenessDetection, text)


def _serialize_ec2_query(
    value: VirtualEdgeNetworkRouteServerPeerLivenessDetection,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(
    el: Element,
) -> VirtualEdgeNetworkRouteServerPeerLivenessDetection:
    return _from_ec2_query_text(el.text or "")
