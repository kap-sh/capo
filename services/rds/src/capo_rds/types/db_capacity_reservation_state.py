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
def _from_query_text(text: str) -> DBCapacityReservationState:
    return cast(DBCapacityReservationState, text)


def _deserialize_query(el: Element) -> DBCapacityReservationState:
    return _from_query_text(el.text or "")
