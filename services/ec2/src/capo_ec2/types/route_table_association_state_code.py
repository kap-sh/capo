"""Generated from Smithy shape ``com.amazonaws.ec2#RouteTableAssociationStateCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RouteTableAssociationStateCode: TypeAlias = Literal[
    "associating",
    "associated",
    "disassociating",
    "disassociated",
    "failed",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> RouteTableAssociationStateCode:
    return cast(RouteTableAssociationStateCode, text)


def deserialize_ec2_query(el: Element) -> RouteTableAssociationStateCode:
    return from_ec2_query_text(el.text or "")
