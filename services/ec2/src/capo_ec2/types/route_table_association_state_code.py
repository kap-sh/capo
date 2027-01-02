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
def _from_ec2_query_text(text: str) -> RouteTableAssociationStateCode:
    return cast(RouteTableAssociationStateCode, text)


def _deserialize_ec2_query(el: Element) -> RouteTableAssociationStateCode:
    return _from_ec2_query_text(el.text or "")
