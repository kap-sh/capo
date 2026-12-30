"""Generated from Smithy shape ``com.amazonaws.ec2#ReservationState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ReservationState: TypeAlias = Literal[
    "active",
    "expired",
    "cancelled",
    "scheduled",
    "pending",
    "failed",
    "delayed",
    "unsupported",
    "payment-pending",
    "payment-failed",
    "retired",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> ReservationState:
    return cast(ReservationState, text)


def deserialize_ec2_query(el: Element) -> ReservationState:
    return from_ec2_query_text(el.text or "")
