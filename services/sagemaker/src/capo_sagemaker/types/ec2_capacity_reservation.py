"""Generated from Smithy shape ``com.amazonaws.sagemaker#Ec2CapacityReservation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ec2_capacity_reservation_id
    import capo_sagemaker.types.task_count


class Ec2CapacityReservation(TypedDict, closed=True):
    ec2_capacity_reservation_id: NotRequired[
        "capo_sagemaker.types.ec2_capacity_reservation_id.Ec2CapacityReservationId"
    ]
    """<p>The unique identifier for an EC2 capacity reservation that's part of the ML capacity reservation.</p>"""
    total_instance_count: NotRequired["capo_sagemaker.types.task_count.TaskCount"]
    """<p>The number of instances that you allocated to the EC2 capacity reservation.</p>"""
    available_instance_count: NotRequired["capo_sagemaker.types.task_count.TaskCount"]
    """<p>The number of instances that are currently available in the EC2 capacity reservation.</p>"""
    used_by_current_endpoint: NotRequired["capo_sagemaker.types.task_count.TaskCount"]
    """<p>The number of instances from the EC2 capacity reservation that are being used by the endpoint.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Ec2CapacityReservation:
    out: Ec2CapacityReservation = {}  # type: ignore[typeddict-item]
    if data.get("Ec2CapacityReservationId") is not None:
        out["ec2_capacity_reservation_id"] = data["Ec2CapacityReservationId"]
    if data.get("TotalInstanceCount") is not None:
        out["total_instance_count"] = data["TotalInstanceCount"]
    if data.get("AvailableInstanceCount") is not None:
        out["available_instance_count"] = data["AvailableInstanceCount"]
    if data.get("UsedByCurrentEndpoint") is not None:
        out["used_by_current_endpoint"] = data["UsedByCurrentEndpoint"]
    return out
