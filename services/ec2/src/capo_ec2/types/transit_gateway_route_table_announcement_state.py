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
def _from_ec2_query_text(text: str) -> TransitGatewayRouteTableAnnouncementState:
    return cast(TransitGatewayRouteTableAnnouncementState, text)


def _deserialize_ec2_query(el: Element) -> TransitGatewayRouteTableAnnouncementState:
    return _from_ec2_query_text(el.text or "")
