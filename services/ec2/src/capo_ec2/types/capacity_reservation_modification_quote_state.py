"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationModificationQuoteState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CapacityReservationModificationQuoteState: TypeAlias = Literal[
    "active",
    "expired",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> CapacityReservationModificationQuoteState:
    return cast(CapacityReservationModificationQuoteState, text)


def _deserialize_ec2_query(el: Element) -> CapacityReservationModificationQuoteState:
    return _from_ec2_query_text(el.text or "")
