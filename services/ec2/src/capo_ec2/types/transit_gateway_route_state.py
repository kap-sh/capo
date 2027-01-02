"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayRouteState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayRouteState: TypeAlias = Literal[
    "pending",
    "active",
    "blackhole",
    "deleting",
    "deleted",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> TransitGatewayRouteState:
    return cast(TransitGatewayRouteState, text)


def _deserialize_ec2_query(el: Element) -> TransitGatewayRouteState:
    return _from_ec2_query_text(el.text or "")
