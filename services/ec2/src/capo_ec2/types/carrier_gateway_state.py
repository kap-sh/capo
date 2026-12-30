"""Generated from Smithy shape ``com.amazonaws.ec2#CarrierGatewayState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CarrierGatewayState: TypeAlias = Literal[
    "pending",
    "available",
    "deleting",
    "deleted",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> CarrierGatewayState:
    return cast(CarrierGatewayState, text)


def deserialize_ec2_query(el: Element) -> CarrierGatewayState:
    return from_ec2_query_text(el.text or "")
