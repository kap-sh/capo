"""Generated from Smithy shape ``com.amazonaws.ec2#VpcPeeringConnectionStateReasonCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VpcPeeringConnectionStateReasonCode: TypeAlias = Literal[
    "initiating-request",
    "pending-acceptance",
    "active",
    "deleted",
    "rejected",
    "failed",
    "expired",
    "provisioning",
    "deleting",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> VpcPeeringConnectionStateReasonCode:
    return cast(VpcPeeringConnectionStateReasonCode, text)


def _deserialize_ec2_query(el: Element) -> VpcPeeringConnectionStateReasonCode:
    return _from_ec2_query_text(el.text or "")
