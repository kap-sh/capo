"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayMulitcastDomainAssociationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayMulitcastDomainAssociationState: TypeAlias = Literal[
    "pendingAcceptance",
    "associating",
    "associated",
    "disassociating",
    "disassociated",
    "rejected",
    "failed",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> TransitGatewayMulitcastDomainAssociationState:
    return cast(TransitGatewayMulitcastDomainAssociationState, text)


def deserialize_ec2_query(el: Element) -> TransitGatewayMulitcastDomainAssociationState:
    return from_ec2_query_text(el.text or "")
