"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListCapacityReservationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_filters
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.next_token


class ListCapacityReservationsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in the response. If more results are available, the response includes a <code>NextToken</code> value.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, the response includes a <code>NextToken</code> value. To retrieve the next set of results, use that token in your next request.</p>"""
    filters: NotRequired[
        "capo_sagemaker.types.capacity_reservation_filters.CapacityReservationFilters"
    ]
    """<p>A filter that returns only the reservations that match it. You can specify one filter. If you don't specify a filter, the response includes all reservations in your account.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListCapacityReservationsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "filters" in value:
        import capo_sagemaker.types.capacity_reservation_filters

        out["Filters"] = (
            capo_sagemaker.types.capacity_reservation_filters.serialize_aws_json_1_1(
                value["filters"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ListCapacityReservationsRequest:
    out: ListCapacityReservationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Filters") is not None:
        import capo_sagemaker.types.capacity_reservation_filters

        out["filters"] = (
            capo_sagemaker.types.capacity_reservation_filters.deserialize_aws_json_1_1(
                data["Filters"]
            )
        )
    return out
