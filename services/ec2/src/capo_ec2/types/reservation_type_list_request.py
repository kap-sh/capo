"""Generated from Smithy shape ``com.amazonaws.ec2#ReservationTypeListRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.fleet_reservation_type

ReservationTypeListRequest: TypeAlias = list[
    "capo_ec2.types.fleet_reservation_type.FleetReservationType"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ReservationTypeListRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.fleet_reservation_type

        capo_ec2.types.fleet_reservation_type._serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )
