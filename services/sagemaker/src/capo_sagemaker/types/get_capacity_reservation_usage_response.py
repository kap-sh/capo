"""Generated from Smithy shape ``com.amazonaws.sagemaker#GetCapacityReservationUsageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.available_instance_count
    import capo_sagemaker.types.capacity_reservation_instance_usage_set
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.sage_maker_capacity_reservation_id
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.total_instance_count


class GetCapacityReservationUsageResponse(TypedDict, closed=True):
    sm_capacity_reservation_id: NotRequired[
        "capo_sagemaker.types.sage_maker_capacity_reservation_id.SageMakerCapacityReservationId"
    ]
    """<p>The ID of the SageMaker Capacity Reservation. The ID is the last part of the ARN and starts with <code>smcr-</code>.</p>"""
    total_instance_count: NotRequired[
        "capo_sagemaker.types.total_instance_count.TotalInstanceCount"
    ]
    """<p>The number of instances in the SageMaker Capacity Reservation.</p>"""
    available_instance_count: NotRequired[
        "capo_sagemaker.types.available_instance_count.AvailableInstanceCount"
    ]
    """<p>The number of instances in the SageMaker Capacity Reservation that are not in use.</p>"""
    last_refresh_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when SageMaker AI last refreshed the usage counts in this response.</p>"""
    instance_usage_set: NotRequired[
        "capo_sagemaker.types.capacity_reservation_instance_usage_set.CapacityReservationInstanceUsageSet"
    ]
    """<p>The instance usage for each account that uses instances from the SageMaker Capacity Reservation, sorted by account ID. Each account appears at most once across all pages. The list is empty when no instances are in use.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response is truncated, SageMaker AI returns this token. To retrieve the next set of results, use this token in your next request.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetCapacityReservationUsageResponse) -> dict:
    out: dict = {}
    if "sm_capacity_reservation_id" in value:
        out["SMCapacityReservationId"] = value["sm_capacity_reservation_id"]
    if "total_instance_count" in value:
        out["TotalInstanceCount"] = value["total_instance_count"]
    if "available_instance_count" in value:
        out["AvailableInstanceCount"] = value["available_instance_count"]
    if "last_refresh_time" in value:
        import capo_sagemaker.types.timestamp

        out["LastRefreshTime"] = capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
            value["last_refresh_time"]
        )
    if "instance_usage_set" in value:
        import capo_sagemaker.types.capacity_reservation_instance_usage_set

        out["InstanceUsageSet"] = (
            capo_sagemaker.types.capacity_reservation_instance_usage_set.serialize_aws_json_1_1(
                value["instance_usage_set"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GetCapacityReservationUsageResponse:
    out: GetCapacityReservationUsageResponse = {}  # type: ignore[typeddict-item]
    if data.get("SMCapacityReservationId") is not None:
        out["sm_capacity_reservation_id"] = data["SMCapacityReservationId"]
    if data.get("TotalInstanceCount") is not None:
        out["total_instance_count"] = data["TotalInstanceCount"]
    if data.get("AvailableInstanceCount") is not None:
        out["available_instance_count"] = data["AvailableInstanceCount"]
    if data.get("LastRefreshTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_refresh_time"] = (
            capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
                data["LastRefreshTime"]
            )
        )
    if data.get("InstanceUsageSet") is not None:
        import capo_sagemaker.types.capacity_reservation_instance_usage_set

        out["instance_usage_set"] = (
            capo_sagemaker.types.capacity_reservation_instance_usage_set.deserialize_aws_json_1_1(
                data["InstanceUsageSet"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
