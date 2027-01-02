"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationAdjustmentStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CapacityReservationAdjustmentStatus: TypeAlias = Literal[
    "requested",
    "applied",
    "rejected",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> CapacityReservationAdjustmentStatus:
    return cast(CapacityReservationAdjustmentStatus, text)


def _deserialize_ec2_query(el: Element) -> CapacityReservationAdjustmentStatus:
    return _from_ec2_query_text(el.text or "")
