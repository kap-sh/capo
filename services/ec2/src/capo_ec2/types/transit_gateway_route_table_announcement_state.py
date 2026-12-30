"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayRouteTableAnnouncementState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayRouteTableAnnouncementState: TypeAlias = Literal[
    "available",
    "pending",
    "failing",
    "failed",
    "deleting",
    "deleted",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> TransitGatewayRouteTableAnnouncementState:
    return cast(TransitGatewayRouteTableAnnouncementState, text)


def deserialize_ec2_query(el: Element) -> TransitGatewayRouteTableAnnouncementState:
    return from_ec2_query_text(el.text or "")
