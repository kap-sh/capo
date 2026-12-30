"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessLogDeliveryStatusCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

VerifiedAccessLogDeliveryStatusCode: TypeAlias = Literal[
    "success",
    "failed",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> VerifiedAccessLogDeliveryStatusCode:
    return cast(VerifiedAccessLogDeliveryStatusCode, text)


def deserialize_ec2_query(el: Element) -> VerifiedAccessLogDeliveryStatusCode:
    return from_ec2_query_text(el.text or "")
