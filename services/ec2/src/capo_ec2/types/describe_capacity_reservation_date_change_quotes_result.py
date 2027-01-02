"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeCapacityReservationDateChangeQuotesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.capacity_reservation_modification_quote_response_set
    import capo_ec2.types.string


class DescribeCapacityReservationDateChangeQuotesResult(TypedDict, closed=True):
    capacity_reservation_modification_quotes: NotRequired[
        "capo_ec2.types.capacity_reservation_modification_quote_response_set.CapacityReservationModificationQuoteResponseSet"
    ]
    """<p>Information about the Capacity Reservation date change quotes.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> DescribeCapacityReservationDateChangeQuotesResult:
    out: DescribeCapacityReservationDateChangeQuotesResult = {}  # type: ignore[typeddict-item]
    child_capacity_reservation_modification_quotes = el.find(
        "capacityReservationModificationQuoteSet"
    )
    if child_capacity_reservation_modification_quotes is not None:
        import capo_ec2.types.capacity_reservation_modification_quote_response_set

        out["capacity_reservation_modification_quotes"] = (
            capo_ec2.types.capacity_reservation_modification_quote_response_set._deserialize_ec2_query(
                child_capacity_reservation_modification_quotes
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
