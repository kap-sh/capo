"""Generated from Smithy shape ``com.amazonaws.ec2#NatGatewayApplianceState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

NatGatewayApplianceState: TypeAlias = Literal[
    "attaching",
    "attached",
    "detaching",
    "detached",
    "attach-failed",
    "detach-failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> NatGatewayApplianceState:
    return cast(NatGatewayApplianceState, text)


def _deserialize_ec2_query(el: Element) -> NatGatewayApplianceState:
    return _from_ec2_query_text(el.text or "")
