"""Generated from Smithy shape ``com.amazonaws.autoscaling#CapacityReservationPreference``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

CapacityReservationPreference: TypeAlias = Literal[
    "capacity-reservations-only",
    "capacity-reservations-first",
    "none",
    "default",
]


# --- awsQuery ser/de ---
def _to_query_text(value: CapacityReservationPreference) -> str:
    return value


def _from_query_text(text: str) -> CapacityReservationPreference:
    return cast(CapacityReservationPreference, text)


def _serialize_query(
    value: CapacityReservationPreference, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> CapacityReservationPreference:
    return _from_query_text(el.text or "")
