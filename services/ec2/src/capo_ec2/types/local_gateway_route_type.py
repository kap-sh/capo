"""Generated from Smithy shape ``com.amazonaws.ec2#LocalGatewayRouteType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

LocalGatewayRouteType: TypeAlias = Literal[
    "static",
    "propagated",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> LocalGatewayRouteType:
    return cast(LocalGatewayRouteType, text)


def deserialize_ec2_query(el: Element) -> LocalGatewayRouteType:
    return from_ec2_query_text(el.text or "")
