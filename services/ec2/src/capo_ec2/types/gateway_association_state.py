"""Generated from Smithy shape ``com.amazonaws.ec2#GatewayAssociationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

GatewayAssociationState: TypeAlias = Literal[
    "associated",
    "not-associated",
    "associating",
    "disassociating",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> GatewayAssociationState:
    return cast(GatewayAssociationState, text)


def _deserialize_ec2_query(el: Element) -> GatewayAssociationState:
    return _from_ec2_query_text(el.text or "")
