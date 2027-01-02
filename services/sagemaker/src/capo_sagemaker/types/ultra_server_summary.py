"""Generated from Smithy shape ``com.amazonaws.sagemaker#UltraServerSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.available_spare_instance_count
    import capo_sagemaker.types.reserved_capacity_instance_type
    import capo_sagemaker.types.ultra_server_count
    import capo_sagemaker.types.ultra_server_type
    import capo_sagemaker.types.unhealthy_instance_count


class UltraServerSummary(TypedDict, closed=True):
    ultra_server_type: NotRequired[
        "capo_sagemaker.types.ultra_server_type.UltraServerType"
    ]
    """<p>The type of UltraServer, such as ml.u-p6e-gb200x72.</p>"""
    instance_type: NotRequired[
        "capo_sagemaker.types.reserved_capacity_instance_type.ReservedCapacityInstanceType"
    ]
    """<p>The Amazon EC2 instance type used in the UltraServer.</p>"""
    ultra_server_count: NotRequired[
        "capo_sagemaker.types.ultra_server_count.UltraServerCount"
    ]
    """<p>The number of UltraServers of this type.</p>"""
    available_spare_instance_count: NotRequired[
        "capo_sagemaker.types.available_spare_instance_count.AvailableSpareInstanceCount"
    ]
    """<p>The number of available spare instances in the UltraServers.</p>"""
    unhealthy_instance_count: NotRequired[
        "capo_sagemaker.types.unhealthy_instance_count.UnhealthyInstanceCount"
    ]
    """<p>The total number of instances across all UltraServers of this type that are currently in an unhealthy state.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UltraServerSummary:
    out: UltraServerSummary = {}  # type: ignore[typeddict-item]
    if data.get("UltraServerType") is not None:
        out["ultra_server_type"] = data["UltraServerType"]
    if data.get("InstanceType") is not None:
        import capo_sagemaker.types.reserved_capacity_instance_type

        out["instance_type"] = (
            capo_sagemaker.types.reserved_capacity_instance_type._deserialize_aws_json_1_1(
                data["InstanceType"]
            )
        )
    if data.get("UltraServerCount") is not None:
        out["ultra_server_count"] = data["UltraServerCount"]
    if data.get("AvailableSpareInstanceCount") is not None:
        out["available_spare_instance_count"] = data["AvailableSpareInstanceCount"]
    if data.get("UnhealthyInstanceCount") is not None:
        out["unhealthy_instance_count"] = data["UnhealthyInstanceCount"]
    return out
