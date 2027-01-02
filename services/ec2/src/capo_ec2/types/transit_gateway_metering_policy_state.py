"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayMeteringPolicyState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayMeteringPolicyState: TypeAlias = Literal[
    "available",
    "deleted",
    "pending",
    "modifying",
    "deleting",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> TransitGatewayMeteringPolicyState:
    return cast(TransitGatewayMeteringPolicyState, text)


def _deserialize_ec2_query(el: Element) -> TransitGatewayMeteringPolicyState:
    return _from_ec2_query_text(el.text or "")
