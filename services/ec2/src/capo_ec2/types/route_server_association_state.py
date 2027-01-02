"""Generated from Smithy shape ``com.amazonaws.ec2#RouteServerAssociationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

RouteServerAssociationState: TypeAlias = Literal[
    "associating",
    "associated",
    "disassociating",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> RouteServerAssociationState:
    return cast(RouteServerAssociationState, text)


def _deserialize_ec2_query(el: Element) -> RouteServerAssociationState:
    return _from_ec2_query_text(el.text or "")
