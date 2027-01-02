"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeHostReservationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.host_reservation_set
    import capo_ec2.types.string


class DescribeHostReservationsResult(TypedDict, closed=True):
    host_reservation_set: NotRequired[
        "capo_ec2.types.host_reservation_set.HostReservationSet"
    ]
    """<p>Details about the reservation's configuration.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeHostReservationsResult:
    out: DescribeHostReservationsResult = {}  # type: ignore[typeddict-item]
    child_host_reservation_set = el.find("hostReservationSet")
    if child_host_reservation_set is not None:
        import capo_ec2.types.host_reservation_set

        out["host_reservation_set"] = (
            capo_ec2.types.host_reservation_set._deserialize_ec2_query(
                child_host_reservation_set
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
