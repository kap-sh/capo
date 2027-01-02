"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayRouteTableState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayRouteTableState: TypeAlias = Literal[
    "pending",
    "available",
    "deleting",
    "deleted",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> TransitGatewayRouteTableState:
    return cast(TransitGatewayRouteTableState, text)


def _deserialize_ec2_query(el: Element) -> TransitGatewayRouteTableState:
    return _from_ec2_query_text(el.text or "")
