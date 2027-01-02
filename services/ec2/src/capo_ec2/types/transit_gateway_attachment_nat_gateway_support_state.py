"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayAttachmentNatGatewaySupportState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayAttachmentNatGatewaySupportState: TypeAlias = Literal[
    "enabled",
    "disabled",
    "enabling",
    "disabling",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> TransitGatewayAttachmentNatGatewaySupportState:
    return cast(TransitGatewayAttachmentNatGatewaySupportState, text)


def _deserialize_ec2_query(
    el: Element,
) -> TransitGatewayAttachmentNatGatewaySupportState:
    return _from_ec2_query_text(el.text or "")
