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
def _from_ec2_query_text(text: str) -> AssociationStatusCode:
    return cast(AssociationStatusCode, text)


def _deserialize_ec2_query(el: Element) -> AssociationStatusCode:
    return _from_ec2_query_text(el.text or "")
