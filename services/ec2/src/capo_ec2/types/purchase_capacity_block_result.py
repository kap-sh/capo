"""Generated from Smithy shape ``com.amazonaws.ec2#PurchaseCapacityBlockResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.capacity_block_set
    import capo_ec2.types.capacity_reservation
    import capo_ec2.types.capacity_reservation_set


class PurchaseCapacityBlockResult(TypedDict, closed=True):
    capacity_reservation: NotRequired[
        "capo_ec2.types.capacity_reservation.CapacityReservation"
    ]
    """<p>The Capacity Reservation.</p>"""
    capacity_blocks: NotRequired["capo_ec2.types.capacity_block_set.CapacityBlockSet"]
    """<p>The Capacity Block.</p>"""
    capacity_reservations: NotRequired[
        "capo_ec2.types.capacity_reservation_set.CapacityReservationSet"
    ]
    """<p>The Capacity Reservations created as a result of the Capacity Block purchase. When a Capacity Block offering contains multiple segments, a separate Capacity Reservation is created for each segment.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PurchaseCapacityBlockResult:
    out: PurchaseCapacityBlockResult = {}  # type: ignore[typeddict-item]
    child_capacity_reservation = el.find("capacityReservation")
    if child_capacity_reservation is not None:
        import capo_ec2.types.capacity_reservation

        out["capacity_reservation"] = (
            capo_ec2.types.capacity_reservation._deserialize_ec2_query(
                child_capacity_reservation
            )
        )
    child_capacity_blocks = el.find("capacityBlockSet")
    if child_capacity_blocks is not None:
        import capo_ec2.types.capacity_block_set

        out["capacity_blocks"] = (
            capo_ec2.types.capacity_block_set._deserialize_ec2_query(
                child_capacity_blocks
            )
        )
    child_capacity_reservations = el.find("capacityReservationSet")
    if child_capacity_reservations is not None:
        import capo_ec2.types.capacity_reservation_set

        out["capacity_reservations"] = (
            capo_ec2.types.capacity_reservation_set._deserialize_ec2_query(
                child_capacity_reservations
            )
        )
    return out
