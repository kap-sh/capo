"""Generated from Smithy shape ``com.amazonaws.sagemaker#UltraServer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.availability_zone
    import capo_sagemaker.types.available_instance_count
    import capo_sagemaker.types.available_spare_instance_count
    import capo_sagemaker.types.configured_spare_instance_count
    import capo_sagemaker.types.in_use_instance_count
    import capo_sagemaker.types.non_empty_string256
    import capo_sagemaker.types.reserved_capacity_instance_type
    import capo_sagemaker.types.total_instance_count
    import capo_sagemaker.types.ultra_server_health_status
    import capo_sagemaker.types.ultra_server_type
    import capo_sagemaker.types.unhealthy_instance_count


class UltraServer(TypedDict, closed=True):
    ultra_server_id: NotRequired[
        "capo_sagemaker.types.non_empty_string256.NonEmptyString256"
    ]
    """<p>The unique identifier for the UltraServer.</p>"""
    ultra_server_type: NotRequired[
        "capo_sagemaker.types.ultra_server_type.UltraServerType"
    ]
    """<p>The type of UltraServer, such as ml.u-p6e-gb200x72.</p>"""
    availability_zone: NotRequired[
        "capo_sagemaker.types.availability_zone.AvailabilityZone"
    ]
    """<p>The name of the Availability Zone where the UltraServer is provisioned.</p>"""
    instance_type: NotRequired[
        "capo_sagemaker.types.reserved_capacity_instance_type.ReservedCapacityInstanceType"
    ]
    """<p>The Amazon EC2 instance type used in the UltraServer.</p>"""
    total_instance_count: NotRequired[
        "capo_sagemaker.types.total_instance_count.TotalInstanceCount"
    ]
    """<p>The total number of instances in this UltraServer.</p>"""
    configured_spare_instance_count: NotRequired[
        "capo_sagemaker.types.configured_spare_instance_count.ConfiguredSpareInstanceCount"
    ]
    """<p>The number of spare instances configured for this UltraServer to provide enhanced resiliency.</p>"""
    available_instance_count: NotRequired[
        "capo_sagemaker.types.available_instance_count.AvailableInstanceCount"
    ]
    """<p>The number of instances currently available for use in this UltraServer.</p>"""
    in_use_instance_count: NotRequired[
        "capo_sagemaker.types.in_use_instance_count.InUseInstanceCount"
    ]
    """<p>The number of instances currently in use in this UltraServer.</p>"""
    available_spare_instance_count: NotRequired[
        "capo_sagemaker.types.available_spare_instance_count.AvailableSpareInstanceCount"
    ]
    """<p>The number of available spare instances in the UltraServer.</p>"""
    unhealthy_instance_count: NotRequired[
        "capo_sagemaker.types.unhealthy_instance_count.UnhealthyInstanceCount"
    ]
    """<p>The number of instances in this UltraServer that are currently in an unhealthy state.</p>"""
    health_status: NotRequired[
        "capo_sagemaker.types.ultra_server_health_status.UltraServerHealthStatus"
    ]
    """<p>The overall health status of the UltraServer.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UltraServer:
    out: UltraServer = {}  # type: ignore[typeddict-item]
    if data.get("UltraServerId") is not None:
        out["ultra_server_id"] = data["UltraServerId"]
    if data.get("UltraServerType") is not None:
        out["ultra_server_type"] = data["UltraServerType"]
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("InstanceType") is not None:
        import capo_sagemaker.types.reserved_capacity_instance_type

        out["instance_type"] = (
            capo_sagemaker.types.reserved_capacity_instance_type._deserialize_aws_json_1_1(
                data["InstanceType"]
            )
        )
    if data.get("TotalInstanceCount") is not None:
        out["total_instance_count"] = data["TotalInstanceCount"]
    if data.get("ConfiguredSpareInstanceCount") is not None:
        out["configured_spare_instance_count"] = data["ConfiguredSpareInstanceCount"]
    if data.get("AvailableInstanceCount") is not None:
        out["available_instance_count"] = data["AvailableInstanceCount"]
    if data.get("InUseInstanceCount") is not None:
        out["in_use_instance_count"] = data["InUseInstanceCount"]
    if data.get("AvailableSpareInstanceCount") is not None:
        out["available_spare_instance_count"] = data["AvailableSpareInstanceCount"]
    if data.get("UnhealthyInstanceCount") is not None:
        out["unhealthy_instance_count"] = data["UnhealthyInstanceCount"]
    if data.get("HealthStatus") is not None:
        import capo_sagemaker.types.ultra_server_health_status

        out["health_status"] = (
            capo_sagemaker.types.ultra_server_health_status._deserialize_aws_json_1_1(
                data["HealthStatus"]
            )
        )
    return out
