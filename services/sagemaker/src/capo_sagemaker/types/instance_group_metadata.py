"""Generated from Smithy shape ``com.amazonaws.sagemaker#InstanceGroupMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation
    import capo_sagemaker.types.security_group_ids


class InstanceGroupMetadata(TypedDict, closed=True):
    failure_message: NotRequired["str"]
    """<p>An error message describing why the instance group level operation (such as creating, scaling, or deleting) failed.</p>"""
    availability_zone_id: NotRequired["str"]
    """<p>The ID of the Availability Zone where the instance group is located.</p>"""
    capacity_reservation: NotRequired[
        "capo_sagemaker.types.capacity_reservation.CapacityReservation"
    ]
    """<p>Information about the Capacity Reservation used by the instance group.</p>"""
    subnet_id: NotRequired["str"]
    """<p>The ID of the subnet where the instance group is located.</p>"""
    security_group_ids: NotRequired[
        "capo_sagemaker.types.security_group_ids.SecurityGroupIds"
    ]
    """<p>A list of security group IDs associated with the instance group.</p>"""
    ami_override: NotRequired["str"]
    """<p>If you use a custom Amazon Machine Image (AMI) for the instance group, this field shows the ID of the custom AMI.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceGroupMetadata:
    out: InstanceGroupMetadata = {}  # type: ignore[typeddict-item]
    if data.get("FailureMessage") is not None:
        out["failure_message"] = data["FailureMessage"]
    if data.get("AvailabilityZoneId") is not None:
        out["availability_zone_id"] = data["AvailabilityZoneId"]
    if data.get("CapacityReservation") is not None:
        import capo_sagemaker.types.capacity_reservation

        out["capacity_reservation"] = (
            capo_sagemaker.types.capacity_reservation._deserialize_aws_json_1_1(
                data["CapacityReservation"]
            )
        )
    if data.get("SubnetId") is not None:
        out["subnet_id"] = data["SubnetId"]
    if data.get("SecurityGroupIds") is not None:
        import capo_sagemaker.types.security_group_ids

        out["security_group_ids"] = (
            capo_sagemaker.types.security_group_ids._deserialize_aws_json_1_1(
                data["SecurityGroupIds"]
            )
        )
    if data.get("AmiOverride") is not None:
        out["ami_override"] = data["AmiOverride"]
    return out
