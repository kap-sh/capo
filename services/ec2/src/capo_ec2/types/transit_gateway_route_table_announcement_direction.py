"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayRouteTableAnnouncementDirection``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayRouteTableAnnouncementDirection: TypeAlias = Literal[
    "outgoing",
    "incoming",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> TransitGatewayRouteTableAnnouncementDirection:
    return cast(TransitGatewayRouteTableAnnouncementDirection, text)


def _deserialize_ec2_query(
    el: Element,
) -> TransitGatewayRouteTableAnnouncementDirection:
    return _from_ec2_query_text(el.text or "")
