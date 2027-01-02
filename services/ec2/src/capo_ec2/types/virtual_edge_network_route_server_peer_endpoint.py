"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkRouteServerPeerEndpoint``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkRouteServerPeerEndpoint: TypeAlias = Literal[
    "endpoint-1",
    "endpoint-2",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: VirtualEdgeNetworkRouteServerPeerEndpoint) -> str:
    return value


def _from_ec2_query_text(text: str) -> VirtualEdgeNetworkRouteServerPeerEndpoint:
    return cast(VirtualEdgeNetworkRouteServerPeerEndpoint, text)


def _serialize_ec2_query(
    value: VirtualEdgeNetworkRouteServerPeerEndpoint,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkRouteServerPeerEndpoint:
    return _from_ec2_query_text(el.text or "")
