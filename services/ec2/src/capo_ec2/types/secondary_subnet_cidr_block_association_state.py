"""Generated from Smithy shape ``com.amazonaws.ec2#SecondarySubnetCidrBlockAssociationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SecondarySubnetCidrBlockAssociationState: TypeAlias = Literal[
    "associating",
    "associated",
    "association-failed",
    "disassociating",
    "disassociated",
    "disassociation-failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> SecondarySubnetCidrBlockAssociationState:
    return cast(SecondarySubnetCidrBlockAssociationState, text)


def _deserialize_ec2_query(el: Element) -> SecondarySubnetCidrBlockAssociationState:
    return _from_ec2_query_text(el.text or "")
