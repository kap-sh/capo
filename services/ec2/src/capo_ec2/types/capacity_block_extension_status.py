"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityBlockExtensionStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CapacityBlockExtensionStatus: TypeAlias = Literal[
    "payment-pending",
    "payment-failed",
    "payment-succeeded",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> CapacityBlockExtensionStatus:
    return cast(CapacityBlockExtensionStatus, text)


def _deserialize_ec2_query(el: Element) -> CapacityBlockExtensionStatus:
    return _from_ec2_query_text(el.text or "")
