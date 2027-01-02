"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationCancellationQuoteState``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CapacityReservationCancellationQuoteState: TypeAlias = Literal[
    "pending",
    "active",
    "expired",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> CapacityReservationCancellationQuoteState:
    return cast(CapacityReservationCancellationQuoteState, text)


def _deserialize_ec2_query(el: Element) -> CapacityReservationCancellationQuoteState:
    return _from_ec2_query_text(el.text or "")
