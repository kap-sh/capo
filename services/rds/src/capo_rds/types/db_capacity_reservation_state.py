"""Generated from Smithy shape ``com.amazonaws.rds#DBCapacityReservationState``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

DBCapacityReservationState: TypeAlias = Literal[
    "active",
    "expired",
    "cancelled",
    "pending",
    "failed",
    "assessing",
    "scheduled",
    "delayed",
    "unsupported",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> DBCapacityReservationState:
    return cast(DBCapacityReservationState, text)


def deserialize_query(el: Element) -> DBCapacityReservationState:
    return from_query_text(el.text or "")
