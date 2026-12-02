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
def serialize_aws_json_1_1(value: DescribeCapacityReservationResponse) -> dict:
    out: dict = {}
    if "capacity_reservation" in value:
        import capo_sagemaker.types.capacity_reservation_detail

        out["CapacityReservation"] = (
            capo_sagemaker.types.capacity_reservation_detail.serialize_aws_json_1_1(
                value["capacity_reservation"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> DescribeCapacityReservationResponse:
    out: DescribeCapacityReservationResponse = {}  # type: ignore[typeddict-item]
    if data.get("CapacityReservation") is not None:
        import capo_sagemaker.types.capacity_reservation_detail

        out["capacity_reservation"] = (
            capo_sagemaker.types.capacity_reservation_detail.deserialize_aws_json_1_1(
                data["CapacityReservation"]
            )
        )
    return out
