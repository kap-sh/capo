"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeInstancesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.reservation_list
    import capo_ec2.types.string


class DescribeInstancesResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""
    reservations: NotRequired["capo_ec2.types.reservation_list.ReservationList"]
    """<p>Information about the reservations.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeInstancesResult:
    out: DescribeInstancesResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_reservations = el.find("reservationSet")
    if child_reservations is not None:
        import capo_ec2.types.reservation_list

        out["reservations"] = capo_ec2.types.reservation_list._deserialize_ec2_query(
            child_reservations
        )
    return out
