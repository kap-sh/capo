"""Generated from Smithy shape ``com.amazonaws.ec2#LocalGatewayRouteState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

LocalGatewayRouteState: TypeAlias = Literal[
    "pending",
    "active",
    "blackhole",
    "deleting",
    "deleted",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> LocalGatewayRouteState:
    return cast(LocalGatewayRouteState, text)


def _deserialize_ec2_query(el: Element) -> LocalGatewayRouteState:
    return _from_ec2_query_text(el.text or "")
