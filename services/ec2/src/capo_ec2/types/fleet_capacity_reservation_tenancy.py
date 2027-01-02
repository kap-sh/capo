"""Generated from Smithy shape ``com.amazonaws.ec2#FleetCapacityReservationTenancy``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FleetCapacityReservationTenancy: TypeAlias = Literal["default",]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: FleetCapacityReservationTenancy) -> str:
    return value


def _from_ec2_query_text(text: str) -> FleetCapacityReservationTenancy:
    return cast(FleetCapacityReservationTenancy, text)


def _serialize_ec2_query(
    value: FleetCapacityReservationTenancy, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> FleetCapacityReservationTenancy:
    return _from_ec2_query_text(el.text or "")
