"""Generated from Smithy shape ``com.amazonaws.ec2#FleetCapacityReservationUsageStrategy``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FleetCapacityReservationUsageStrategy: TypeAlias = Literal[
    "use-capacity-reservations-first",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: FleetCapacityReservationUsageStrategy) -> str:
    return value


def _from_ec2_query_text(text: str) -> FleetCapacityReservationUsageStrategy:
    return cast(FleetCapacityReservationUsageStrategy, text)


def _serialize_ec2_query(
    value: FleetCapacityReservationUsageStrategy,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> FleetCapacityReservationUsageStrategy:
    return _from_ec2_query_text(el.text or "")
