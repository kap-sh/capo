"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeResourceAssociationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_arn
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.next_token


class DescribeResourceAssociationsRequest(TypedDict, closed=True):
    sm_capacity_reservation_arn: NotRequired[
        "capo_sagemaker.types.capacity_reservation_arn.CapacityReservationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the SageMaker Capacity Reservation. The ARN has the format <code>arn:aws:sagemaker:region:account-id:sm-capacity-reservation/smcr-id</code>.</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in the response. If more results are available, the response includes a <code>NextToken</code> value.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, the response includes a <code>NextToken</code> value. To retrieve the next set of results, use that token in your next request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeResourceAssociationsRequest) -> dict:
    out: dict = {}
    if "sm_capacity_reservation_arn" in value:
        out["SMCapacityReservationArn"] = value["sm_capacity_reservation_arn"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
