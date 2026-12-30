"""Generated from Smithy shape ``com.amazonaws.ec2#NatGatewayApplianceModifyState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

NatGatewayApplianceModifyState: TypeAlias = Literal[
    "modifying",
    "completed",
    "failed",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> NatGatewayApplianceModifyState:
    return cast(NatGatewayApplianceModifyState, text)


def deserialize_ec2_query(el: Element) -> NatGatewayApplianceModifyState:
    return from_ec2_query_text(el.text or "")
