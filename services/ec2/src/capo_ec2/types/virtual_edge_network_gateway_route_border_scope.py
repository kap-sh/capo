"""Generated from Smithy shape ``com.amazonaws.ec2#VirtualEdgeNetworkGatewayRouteBorderScope``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VirtualEdgeNetworkGatewayRouteBorderScope: TypeAlias = Literal[
    "region",
    "continental",
    "global",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VirtualEdgeNetworkGatewayRouteBorderScope:
    return cast(VirtualEdgeNetworkGatewayRouteBorderScope, text)


def _deserialize_ec2_query(el: Element) -> VirtualEdgeNetworkGatewayRouteBorderScope:
    return _from_ec2_query_text(el.text or "")
