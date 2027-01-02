"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationBillingRequestStatus``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CapacityReservationBillingRequestStatus: TypeAlias = Literal[
    "pending",
    "accepted",
    "rejected",
    "cancelled",
    "revoked",
    "expired",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> CapacityReservationBillingRequestStatus:
    return cast(CapacityReservationBillingRequestStatus, text)


def _deserialize_ec2_query(el: Element) -> CapacityReservationBillingRequestStatus:
    return _from_ec2_query_text(el.text or "")
