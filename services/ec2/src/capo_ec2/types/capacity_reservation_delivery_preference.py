"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationDeliveryPreference``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

CapacityReservationDeliveryPreference: TypeAlias = Literal[
    "fixed",
    "incremental",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: CapacityReservationDeliveryPreference) -> str:
    return value


def _from_ec2_query_text(text: str) -> CapacityReservationDeliveryPreference:
    return cast(CapacityReservationDeliveryPreference, text)


def _serialize_ec2_query(
    value: CapacityReservationDeliveryPreference,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> CapacityReservationDeliveryPreference:
    return _from_ec2_query_text(el.text or "")
