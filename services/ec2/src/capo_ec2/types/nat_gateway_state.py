"""Generated from Smithy shape ``com.amazonaws.ec2#NatGatewayState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

NatGatewayState: TypeAlias = Literal[
    "pending",
    "failed",
    "available",
    "deleting",
    "deleted",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> NatGatewayState:
    return cast(NatGatewayState, text)


def _deserialize_ec2_query(el: Element) -> NatGatewayState:
    return _from_ec2_query_text(el.text or "")
