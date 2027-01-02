"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayPeeringAttachmentMultipathResilienceStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayPeeringAttachmentMultipathResilienceStatus: TypeAlias = Literal[
    "pending",
    "enabled",
    "disabled",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(
    text: str,
) -> TransitGatewayPeeringAttachmentMultipathResilienceStatus:
    return cast(TransitGatewayPeeringAttachmentMultipathResilienceStatus, text)


def _deserialize_ec2_query(
    el: Element,
) -> TransitGatewayPeeringAttachmentMultipathResilienceStatus:
    return _from_ec2_query_text(el.text or "")
