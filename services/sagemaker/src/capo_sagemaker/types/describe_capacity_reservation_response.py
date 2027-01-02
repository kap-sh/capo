"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeCapacityReservationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_detail


class DescribeCapacityReservationResponse(TypedDict, closed=True):
    capacity_reservation: NotRequired[
        "capo_sagemaker.types.capacity_reservation_detail.CapacityReservationDetail"
    ]
    """<p>Details about the SageMaker Capacity Reservation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeCapacityReservationResponse:
    out: DescribeCapacityReservationResponse = {}  # type: ignore[typeddict-item]
    if data.get("CapacityReservation") is not None:
        import capo_sagemaker.types.capacity_reservation_detail

        out["capacity_reservation"] = (
            capo_sagemaker.types.capacity_reservation_detail._deserialize_aws_json_1_1(
                data["CapacityReservation"]
            )
        )
    return out
