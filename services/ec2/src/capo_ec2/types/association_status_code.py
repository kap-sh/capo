"""Generated from Smithy shape ``com.amazonaws.ec2#AssociationStatusCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AssociationStatusCode: TypeAlias = Literal[
    "associating",
    "associated",
    "association-failed",
    "disassociating",
    "disassociated",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> AssociationStatusCode:
    return cast(AssociationStatusCode, text)


def deserialize_ec2_query(el: Element) -> AssociationStatusCode:
    return from_ec2_query_text(el.text or "")
