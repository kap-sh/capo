"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayState: TypeAlias = Literal[
    "pending",
    "available",
    "modifying",
    "deleting",
    "deleted",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> TransitGatewayState:
    return cast(TransitGatewayState, text)


def _deserialize_ec2_query(el: Element) -> TransitGatewayState:
    return _from_ec2_query_text(el.text or "")
