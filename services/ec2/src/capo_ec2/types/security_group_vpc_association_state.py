"""Generated from Smithy shape ``com.amazonaws.ec2#SecurityGroupVpcAssociationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

SecurityGroupVpcAssociationState: TypeAlias = Literal[
    "associating",
    "associated",
    "association-failed",
    "disassociating",
    "disassociated",
    "disassociation-failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> SecurityGroupVpcAssociationState:
    return cast(SecurityGroupVpcAssociationState, text)


def _deserialize_ec2_query(el: Element) -> SecurityGroupVpcAssociationState:
    return _from_ec2_query_text(el.text or "")
