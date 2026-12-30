"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerAssociationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RouteServerAssociationState: TypeAlias = Literal[
    "associating",
    "associated",
    "disassociating",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> RouteServerAssociationState:
    return cast(RouteServerAssociationState, text)


def deserialize_ec2_query(el: Element) -> RouteServerAssociationState:
    return from_ec2_query_text(el.text or "")
