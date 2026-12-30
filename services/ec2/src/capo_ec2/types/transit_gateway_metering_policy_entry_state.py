"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayMeteringPolicyEntryState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayMeteringPolicyEntryState: TypeAlias = Literal[
    "available",
    "deleted",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> TransitGatewayMeteringPolicyEntryState:
    return cast(TransitGatewayMeteringPolicyEntryState, text)


def deserialize_ec2_query(el: Element) -> TransitGatewayMeteringPolicyEntryState:
    return from_ec2_query_text(el.text or "")
