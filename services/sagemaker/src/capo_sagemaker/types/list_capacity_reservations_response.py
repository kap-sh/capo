"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListCapacityReservationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_summaries
    import capo_sagemaker.types.next_token


class ListCapacityReservationsResponse(TypedDict, closed=True):
    capacity_reservation_summaries: NotRequired[
        "capo_sagemaker.types.capacity_reservation_summaries.CapacityReservationSummaries"
    ]
    """<p>Summaries of the SageMaker Capacity Reservations in your account.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker AI returns this token. To retrieve the next set of results, use this token in your next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCapacityReservationsResponse:
    out: ListCapacityReservationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("CapacityReservationSummaries") is not None:
        import capo_sagemaker.types.capacity_reservation_summaries

        out["capacity_reservation_summaries"] = (
            capo_sagemaker.types.capacity_reservation_summaries._deserialize_aws_json_1_1(
                data["CapacityReservationSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
