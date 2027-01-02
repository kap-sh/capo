"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeHostReservationOfferingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.describe_host_reservations_max_results
    import capo_ec2.types.filter_list
    import capo_ec2.types.integer
    import capo_ec2.types.offering_id
    import capo_ec2.types.string


class DescribeHostReservationOfferingsRequest(TypedDict, closed=True):
    filter: NotRequired["capo_ec2.types.filter_list.FilterList"]
    """<p>The filters.</p> <ul> <li> <p> <code>instance-family</code> - The instance family of the offering (for example, <code>m4</code>).</p> </li> <li> <p> <code>payment-option</code> - The payment option (<code>NoUpfront</code> | <code>PartialUpfront</code> | <code>AllUpfront</code>).</p> </li> </ul>"""
    max_duration: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>This is the maximum duration of the reservation to purchase, specified in seconds. Reservations are available in one-year and three-year terms. The number of seconds specified must be the number of seconds in a year (365x24x60x60) times one of the supported durations (1 or 3). For example, specify 94608000 for three years.</p>"""
    max_results: NotRequired[
        "capo_ec2.types.describe_host_reservations_max_results.DescribeHostReservationsMaxResults"
    ]
    """<p>The maximum number of results to return for the request in a single page. The remaining results can be seen by sending another request with the returned <code>nextToken</code> value. This value can be between 5 and 500. If <code>maxResults</code> is given a larger value than 500, you receive an error.</p>"""
    min_duration: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>This is the minimum duration of the reservation you'd like to purchase, specified in seconds. Reservations are available in one-year and three-year terms. The number of seconds specified must be the number of seconds in a year (365x24x60x60) times one of the supported durations (1 or 3). For example, specify 31536000 for one year.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results.</p>"""
    offering_id: NotRequired["capo_ec2.types.offering_id.OfferingId"]
    """<p>The ID of the reservation offering.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeHostReservationOfferingsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "filter" in value:
        import capo_ec2.types.filter_list

        capo_ec2.types.filter_list._serialize_ec2_query(
            value["filter"], pairs, f"{key_prefix}Filter"
        )
    if "max_duration" in value:
        pairs.append((f"{key_prefix}MaxDuration", str(value["max_duration"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "min_duration" in value:
        pairs.append((f"{key_prefix}MinDuration", str(value["min_duration"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "offering_id" in value:
        pairs.append((f"{key_prefix}OfferingId", str(value["offering_id"])))
