"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityBlockResourceState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CapacityBlockResourceState: TypeAlias = Literal[
    "active",
    "expired",
    "unavailable",
    "cancelled",
    "failed",
    "scheduled",
    "payment-pending",
    "payment-failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> CapacityBlockResourceState:
    return cast(CapacityBlockResourceState, text)


def _deserialize_ec2_query(el: Element) -> CapacityBlockResourceState:
    return _from_ec2_query_text(el.text or "")
