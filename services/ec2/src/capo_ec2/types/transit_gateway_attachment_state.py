"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayAttachmentState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayAttachmentState: TypeAlias = Literal[
    "initiating",
    "initiatingRequest",
    "pendingAcceptance",
    "rollingBack",
    "pending",
    "available",
    "modifying",
    "deleting",
    "deleted",
    "failed",
    "rejected",
    "rejecting",
    "failing",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> TransitGatewayAttachmentState:
    return cast(TransitGatewayAttachmentState, text)


def _deserialize_ec2_query(el: Element) -> TransitGatewayAttachmentState:
    return _from_ec2_query_text(el.text or "")
