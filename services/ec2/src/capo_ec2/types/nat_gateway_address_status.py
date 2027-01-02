"""Generated from Smithy shape ``com.amazonaws.ec2#NatGatewayAddressStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

NatGatewayAddressStatus: TypeAlias = Literal[
    "assigning",
    "unassigning",
    "associating",
    "disassociating",
    "succeeded",
    "failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> NatGatewayAddressStatus:
    return cast(NatGatewayAddressStatus, text)


def _deserialize_ec2_query(el: Element) -> NatGatewayAddressStatus:
    return _from_ec2_query_text(el.text or "")
