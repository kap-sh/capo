"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.account_id
    import capo_sagemaker.types.availability_zone
    import capo_sagemaker.types.capacity_reservation_arn
    import capo_sagemaker.types.capacity_reservation_availability_zone_id
    import capo_sagemaker.types.capacity_reservation_instance_type
    import capo_sagemaker.types.capacity_reservation_status
    import capo_sagemaker.types.sage_maker_capacity_reservation_id
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.total_instance_count


class CapacityReservationSummary(TypedDict, closed=True):
    sm_capacity_reservation_arn: NotRequired[
        "capo_sagemaker.types.capacity_reservation_arn.CapacityReservationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the SageMaker Capacity Reservation.</p>"""
    sm_capacity_reservation_id: NotRequired[
        "capo_sagemaker.types.sage_maker_capacity_reservation_id.SageMakerCapacityReservationId"
    ]
    """<p>The ID of the SageMaker Capacity Reservation. The ID is the last part of the ARN and starts with <code>smcr-</code>.</p>"""
    owner: NotRequired["capo_sagemaker.types.account_id.AccountId"]
    """<p>The ID of the Amazon Web Services account that owns the SageMaker Capacity Reservation.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.capacity_reservation_status.CapacityReservationStatus"
    ]
    """<p>The status of the SageMaker Capacity Reservation. SageMaker AI sets the status from the start and end times of the reservation. Valid values:</p> <dl> <dt>Scheduled</dt> <dd> <p>The current time is before <code>StartTime</code>.</p> </dd> <dt>Active</dt> <dd> <p>The current time is between <code>StartTime</code> and <code>EndTime</code>. You can use the reserved instances.</p> </dd> <dt>Expired</dt> <dd> <p>The current time is at or after <code>EndTime</code>.</p> </dd> </dl>"""
    instance_type: NotRequired[
        "capo_sagemaker.types.capacity_reservation_instance_type.CapacityReservationInstanceType"
    ]
    """<p>The SageMaker AI instance type of the reserved instances, for example <code>ml.p5.48xlarge</code>.</p>"""
    availability_zone: NotRequired[
        "capo_sagemaker.types.availability_zone.AvailabilityZone"
    ]
    """<p>The name of the Availability Zone of the reserved instances, for example <code>us-east-1a</code>. Availability Zone names can map to different physical zones in different accounts. To identify the same zone across accounts, use <code>AvailabilityZoneId</code>.</p>"""
    availability_zone_id: NotRequired[
        "capo_sagemaker.types.capacity_reservation_availability_zone_id.CapacityReservationAvailabilityZoneId"
    ]
    """<p>The ID of the Availability Zone of the reserved instances, for example <code>use1-az1</code>. An Availability Zone ID identifies the same physical zone in every account.</p>"""
    total_instance_count: NotRequired[
        "capo_sagemaker.types.total_instance_count.TotalInstanceCount"
    ]
    """<p>The number of instances in the SageMaker Capacity Reservation.</p>"""
    start_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the reserved instances become available.</p>"""
    end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the SageMaker Capacity Reservation ends. This value is not returned if the reservation has no end time.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the SageMaker Capacity Reservation was created.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CapacityReservationSummary) -> dict:
    out: dict = {}
    if "sm_capacity_reservation_arn" in value:
        out["SMCapacityReservationArn"] = value["sm_capacity_reservation_arn"]
    if "sm_capacity_reservation_id" in value:
        out["SMCapacityReservationId"] = value["sm_capacity_reservation_id"]
    if "owner" in value:
        out["Owner"] = value["owner"]
    if "status" in value:
        import capo_sagemaker.types.capacity_reservation_status

        out["Status"] = (
            capo_sagemaker.types.capacity_reservation_status.serialize_aws_json_1_1(
                value["status"]
            )
        )
    if "instance_type" in value:
        out["InstanceType"] = value["instance_type"]
    if "availability_zone" in value:
        out["AvailabilityZone"] = value["availability_zone"]
    if "availability_zone_id" in value:
        out["AvailabilityZoneId"] = value["availability_zone_id"]
    if "total_instance_count" in value:
        out["TotalInstanceCount"] = value["total_instance_count"]
    if "start_time" in value:
        import capo_sagemaker.types.timestamp

        out["StartTime"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["start_time"]
        )
    if "end_time" in value:
        import capo_sagemaker.types.timestamp

        out["EndTime"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["end_time"]
        )
    if "creation_time" in value:
        import capo_sagemaker.types.timestamp

        out["CreationTime"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["creation_time"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CapacityReservationSummary:
    out: CapacityReservationSummary = {}  # type: ignore[typeddict-item]
    if data.get("SMCapacityReservationArn") is not None:
        out["sm_capacity_reservation_arn"] = data["SMCapacityReservationArn"]
    if data.get("SMCapacityReservationId") is not None:
        out["sm_capacity_reservation_id"] = data["SMCapacityReservationId"]
    if data.get("Owner") is not None:
        out["owner"] = data["Owner"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.capacity_reservation_status

        out["status"] = (
            capo_sagemaker.types.capacity_reservation_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("InstanceType") is not None:
        out["instance_type"] = data["InstanceType"]
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("AvailabilityZoneId") is not None:
        out["availability_zone_id"] = data["AvailabilityZoneId"]
    if data.get("TotalInstanceCount") is not None:
        out["total_instance_count"] = data["TotalInstanceCount"]
    if data.get("StartTime") is not None:
        import capo_sagemaker.types.timestamp

        out["start_time"] = capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["end_time"] = capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    return out
