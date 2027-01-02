"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayAttachmentStatusType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

TransitGatewayAttachmentStatusType: TypeAlias = Literal[
    "pending-acceptance",
    "pending",
    "rejected",
    "available",
    "deleting",
    "deleted",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> TransitGatewayAttachmentStatusType:
    return cast(TransitGatewayAttachmentStatusType, text)


def _deserialize_ec2_query(el: Element) -> TransitGatewayAttachmentStatusType:
    return _from_ec2_query_text(el.text or "")
