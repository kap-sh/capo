"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayRouteType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayRouteType: TypeAlias = Literal[
    "static",
    "propagated",
    "system",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> TransitGatewayRouteType:
    return cast(TransitGatewayRouteType, text)


def _deserialize_ec2_query(el: Element) -> TransitGatewayRouteType:
    return _from_ec2_query_text(el.text or "")
