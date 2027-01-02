"""Generated from Smithy shape ``com.amazonaws.ec2#ReservationFleetInstanceSpecificationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.reservation_fleet_instance_specification

ReservationFleetInstanceSpecificationList: TypeAlias = list[
    "capo_ec2.types.reservation_fleet_instance_specification.ReservationFleetInstanceSpecification"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ReservationFleetInstanceSpecificationList,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.reservation_fleet_instance_specification

        capo_ec2.types.reservation_fleet_instance_specification._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
