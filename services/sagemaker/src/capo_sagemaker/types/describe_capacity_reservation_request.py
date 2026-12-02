"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeCapacityReservationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_arn


class DescribeCapacityReservationRequest(TypedDict, closed=True):
    sm_capacity_reservation_arn: NotRequired[
        "capo_sagemaker.types.capacity_reservation_arn.CapacityReservationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the SageMaker Capacity Reservation. The ARN has the format <code>arn:aws:sagemaker:region:account-id:sm-capacity-reservation/smcr-id</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DescribeCapacityReservationRequest) -> dict:
    out: dict = {}
    if "sm_capacity_reservation_arn" in value:
        out["SMCapacityReservationArn"] = value["sm_capacity_reservation_arn"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeCapacityReservationRequest:
    out: DescribeCapacityReservationRequest = {}  # type: ignore[typeddict-item]
    if data.get("SMCapacityReservationArn") is not None:
        out["sm_capacity_reservation_arn"] = data["SMCapacityReservationArn"]
    return out
