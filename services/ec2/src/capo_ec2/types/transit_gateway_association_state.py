"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayAssociationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayAssociationState: TypeAlias = Literal[
    "associating",
    "associated",
    "disassociating",
    "disassociated",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> TransitGatewayAssociationState:
    return cast(TransitGatewayAssociationState, text)


def _deserialize_ec2_query(el: Element) -> TransitGatewayAssociationState:
    return _from_ec2_query_text(el.text or "")
