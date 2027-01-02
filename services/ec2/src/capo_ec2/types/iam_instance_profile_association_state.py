"""Generated from Smithy shape ``com.amazonaws.ec2#IamInstanceProfileAssociationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

IamInstanceProfileAssociationState: TypeAlias = Literal[
    "associating",
    "associated",
    "disassociating",
    "disassociated",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> IamInstanceProfileAssociationState:
    return cast(IamInstanceProfileAssociationState, text)


def _deserialize_ec2_query(el: Element) -> IamInstanceProfileAssociationState:
    return _from_ec2_query_text(el.text or "")
