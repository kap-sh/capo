"""Generated from Smithy shape ``com.amazonaws.ec2#InterruptibleCapacityReservationAllocationStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

InterruptibleCapacityReservationAllocationStatus: TypeAlias = Literal[
    "pending",
    "active",
    "updating",
    "canceling",
    "canceled",
    "failed",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> InterruptibleCapacityReservationAllocationStatus:
    return cast(InterruptibleCapacityReservationAllocationStatus, text)


def _deserialize_ec2_query(
    el: Element,
) -> InterruptibleCapacityReservationAllocationStatus:
    return _from_ec2_query_text(el.text or "")
