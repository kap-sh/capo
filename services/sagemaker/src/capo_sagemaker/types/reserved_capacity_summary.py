"""Generated from Smithy shape ``com.amazonaws.sagemaker#ReservedCapacitySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.availability_zone
    import capo_sagemaker.types.availability_zone_id
    import capo_sagemaker.types.reserved_capacity_arn
    import capo_sagemaker.types.reserved_capacity_duration_hours
    import capo_sagemaker.types.reserved_capacity_duration_minutes
    import capo_sagemaker.types.reserved_capacity_instance_type
    import capo_sagemaker.types.reserved_capacity_status
    import capo_sagemaker.types.reserved_capacity_type
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.total_instance_count
    import capo_sagemaker.types.ultra_server_count
    import capo_sagemaker.types.ultra_server_type


class ReservedCapacitySummary(TypedDict, closed=True):
    reserved_capacity_arn: NotRequired[
        "capo_sagemaker.types.reserved_capacity_arn.ReservedCapacityArn"
    ]
    """<p>The Amazon Resource Name (ARN); of the reserved capacity.</p>"""
    reserved_capacity_type: NotRequired[
        "capo_sagemaker.types.reserved_capacity_type.ReservedCapacityType"
    ]
    """<p>The type of reserved capacity.</p>"""
    ultra_server_type: NotRequired[
        "capo_sagemaker.types.ultra_server_type.UltraServerType"
    ]
    """<p>The type of UltraServer included in this reserved capacity, such as ml.u-p6e-gb200x72.</p>"""
    ultra_server_count: NotRequired[
        "capo_sagemaker.types.ultra_server_count.UltraServerCount"
    ]
    """<p>The number of UltraServers included in this reserved capacity.</p>"""
    instance_type: NotRequired[
        "capo_sagemaker.types.reserved_capacity_instance_type.ReservedCapacityInstanceType"
    ]
    """<p>The instance type for the reserved capacity.</p>"""
    total_instance_count: NotRequired[
        "capo_sagemaker.types.total_instance_count.TotalInstanceCount"
    ]
    """<p>The total number of instances in the reserved capacity.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.reserved_capacity_status.ReservedCapacityStatus"
    ]
    """<p>The current status of the reserved capacity.</p>"""
    availability_zone: NotRequired[
        "capo_sagemaker.types.availability_zone.AvailabilityZone"
    ]
    """<p>The availability zone for the reserved capacity.</p>"""
    availability_zone_id: NotRequired[
        "capo_sagemaker.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The Availability Zone ID of the reserved capacity.</p>"""
    duration_hours: NotRequired[
        "capo_sagemaker.types.reserved_capacity_duration_hours.ReservedCapacityDurationHours"
    ]
    """<p>The number of whole hours in the total duration for this reserved capacity.</p>"""
    duration_minutes: NotRequired[
        "capo_sagemaker.types.reserved_capacity_duration_minutes.ReservedCapacityDurationMinutes"
    ]
    """<p>The additional minutes beyond whole hours in the total duration for this reserved capacity.</p>"""
    start_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The start time of the reserved capacity.</p>"""
    end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The end time of the reserved capacity.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReservedCapacitySummary:
    out: ReservedCapacitySummary = {}  # type: ignore[typeddict-item]
    if data.get("ReservedCapacityArn") is not None:
        out["reserved_capacity_arn"] = data["ReservedCapacityArn"]
    if data.get("ReservedCapacityType") is not None:
        import capo_sagemaker.types.reserved_capacity_type

        out["reserved_capacity_type"] = (
            capo_sagemaker.types.reserved_capacity_type._deserialize_aws_json_1_1(
                data["ReservedCapacityType"]
            )
        )
    if data.get("UltraServerType") is not None:
        out["ultra_server_type"] = data["UltraServerType"]
    if data.get("UltraServerCount") is not None:
        out["ultra_server_count"] = data["UltraServerCount"]
    if data.get("InstanceType") is not None:
        import capo_sagemaker.types.reserved_capacity_instance_type

        out["instance_type"] = (
            capo_sagemaker.types.reserved_capacity_instance_type._deserialize_aws_json_1_1(
                data["InstanceType"]
            )
        )
    if data.get("TotalInstanceCount") is not None:
        out["total_instance_count"] = data["TotalInstanceCount"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.reserved_capacity_status

        out["status"] = (
            capo_sagemaker.types.reserved_capacity_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("AvailabilityZoneId") is not None:
        out["availability_zone_id"] = data["AvailabilityZoneId"]
    if data.get("DurationHours") is not None:
        out["duration_hours"] = data["DurationHours"]
    if data.get("DurationMinutes") is not None:
        out["duration_minutes"] = data["DurationMinutes"]
    if data.get("StartTime") is not None:
        import capo_sagemaker.types.timestamp

        out["start_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["end_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    return out
