"""Generated from Smithy shape ``com.amazonaws.ec2#AsnAssociationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AsnAssociationState: TypeAlias = Literal[
    "disassociated",
    "failed-disassociation",
    "failed-association",
    "pending-disassociation",
    "pending-association",
    "associated",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> AsnAssociationState:
    return cast(AsnAssociationState, text)


def _deserialize_ec2_query(el: Element) -> AsnAssociationState:
    return _from_ec2_query_text(el.text or "")
