"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayMulticastDomainState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayMulticastDomainState: TypeAlias = Literal[
    "pending",
    "available",
    "deleting",
    "deleted",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> TransitGatewayMulticastDomainState:
    return cast(TransitGatewayMulticastDomainState, text)


def deserialize_ec2_query(el: Element) -> TransitGatewayMulticastDomainState:
    return from_ec2_query_text(el.text or "")
