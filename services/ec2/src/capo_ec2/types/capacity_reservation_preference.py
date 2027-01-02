"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationPreference``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CapacityReservationPreference: TypeAlias = Literal[
    "capacity-reservations-only",
    "open",
    "none",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: CapacityReservationPreference) -> str:
    return value


def _from_ec2_query_text(text: str) -> CapacityReservationPreference:
    return cast(CapacityReservationPreference, text)


def _serialize_ec2_query(
    value: CapacityReservationPreference, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> CapacityReservationPreference:
    return _from_ec2_query_text(el.text or "")
