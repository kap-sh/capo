"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkCidrBlockAssociationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SecondaryNetworkCidrBlockAssociationState: TypeAlias = Literal[
    "associating",
    "associated",
    "association-failed",
    "disassociating",
    "disassociated",
    "disassociation-failed",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> SecondaryNetworkCidrBlockAssociationState:
    return cast(SecondaryNetworkCidrBlockAssociationState, text)


def deserialize_ec2_query(el: Element) -> SecondaryNetworkCidrBlockAssociationState:
    return from_ec2_query_text(el.text or "")
