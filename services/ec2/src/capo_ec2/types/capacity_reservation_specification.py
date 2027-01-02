"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.capacity_reservation_preference
    import capo_ec2.types.capacity_reservation_target


class CapacityReservationSpecification(TypedDict, closed=True):
    capacity_reservation_preference: NotRequired[
        "capo_ec2.types.capacity_reservation_preference.CapacityReservationPreference"
    ]
    """<p>Indicates the instance's Capacity Reservation preferences. Possible preferences include:</p> <ul> <li> <p> <code>capacity-reservations-only</code> - The instance will only run in a Capacity Reservation or Capacity Reservation group. If capacity isn't available, the instance will fail to launch.</p> </li> <li> <p> <code>open</code> - The instance can run in any <code>open</code> Capacity Reservation that has matching attributes (instance type, platform, Availability Zone, and tenancy). If capacity isn't available, the instance runs as an On-Demand Instance.</p> </li> <li> <p> <code>none</code> - The instance doesn't run in a Capacity Reservation even if one is available. The instance runs as an On-Demand Instance.</p> </li> </ul>"""
    capacity_reservation_target: NotRequired[
        "capo_ec2.types.capacity_reservation_target.CapacityReservationTarget"
    ]
    """<p>Information about the target Capacity Reservation or Capacity Reservation group.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CapacityReservationSpecification, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "capacity_reservation_preference" in value:
        import capo_ec2.types.capacity_reservation_preference

        capo_ec2.types.capacity_reservation_preference._serialize_ec2_query(
            value["capacity_reservation_preference"],
            pairs,
            f"{key_prefix}CapacityReservationPreference",
        )
    if "capacity_reservation_target" in value:
        import capo_ec2.types.capacity_reservation_target

        capo_ec2.types.capacity_reservation_target._serialize_ec2_query(
            value["capacity_reservation_target"],
            pairs,
            f"{key_prefix}CapacityReservationTarget",
        )
