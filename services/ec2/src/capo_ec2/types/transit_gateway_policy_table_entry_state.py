"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayPolicyTableEntryState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayPolicyTableEntryState: TypeAlias = Literal[
    "active",
    "deleted",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> TransitGatewayPolicyTableEntryState:
    return cast(TransitGatewayPolicyTableEntryState, text)


def _deserialize_ec2_query(el: Element) -> TransitGatewayPolicyTableEntryState:
    return _from_ec2_query_text(el.text or "")
