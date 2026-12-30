"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayPrefixListReferenceState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayPrefixListReferenceState: TypeAlias = Literal[
    "pending",
    "available",
    "modifying",
    "deleting",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> TransitGatewayPrefixListReferenceState:
    return cast(TransitGatewayPrefixListReferenceState, text)


def deserialize_ec2_query(el: Element) -> TransitGatewayPrefixListReferenceState:
    return from_ec2_query_text(el.text or "")
