"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeCapacityReservationTopologyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.capacity_reservation_topology_set
    import capo_ec2.types.string


class DescribeCapacityReservationTopologyResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""
    capacity_reservations: NotRequired[
        "capo_ec2.types.capacity_reservation_topology_set.CapacityReservationTopologySet"
    ]
    """<p>Information about the topology of each Capacity Reservation.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeCapacityReservationTopologyResult:
    out: DescribeCapacityReservationTopologyResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_capacity_reservations = el.find("capacityReservationSet")
    if child_capacity_reservations is not None:
        import capo_ec2.types.capacity_reservation_topology_set

        out["capacity_reservations"] = (
            capo_ec2.types.capacity_reservation_topology_set._deserialize_ec2_query(
                child_capacity_reservations
            )
        )
    return out
