"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayPropagationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayPropagationState: TypeAlias = Literal[
    "enabling",
    "enabled",
    "disabling",
    "disabled",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> TransitGatewayPropagationState:
    return cast(TransitGatewayPropagationState, text)


def deserialize_ec2_query(el: Element) -> TransitGatewayPropagationState:
    return from_ec2_query_text(el.text or "")
