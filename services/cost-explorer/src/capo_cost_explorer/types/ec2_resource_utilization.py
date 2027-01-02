"""Generated from Smithy shape ``com.amazonaws.costexplorer#EC2ResourceUtilization``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.disk_resource_utilization
    import capo_cost_explorer.types.ebs_resource_utilization
    import capo_cost_explorer.types.generic_string
    import capo_cost_explorer.types.network_resource_utilization


class EC2ResourceUtilization(TypedDict, closed=True):
    max_cpu_utilization_percentage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The maximum observed or expected CPU utilization of the instance.</p>"""
    max_memory_utilization_percentage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The maximum observed or expected memory utilization of the instance.</p>"""
    max_storage_utilization_percentage: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The maximum observed or expected storage utilization of the instance. This doesn't include EBS storage.</p>"""
    ebs_resource_utilization: NotRequired[
        "capo_cost_explorer.types.ebs_resource_utilization.EBSResourceUtilization"
    ]
    """<p>The EBS field that contains a list of EBS metrics that are associated with the current instance. </p>"""
    disk_resource_utilization: NotRequired[
        "capo_cost_explorer.types.disk_resource_utilization.DiskResourceUtilization"
    ]
    """<p>The field that contains a list of disk (local storage) metrics that are associated with the current instance. </p>"""
    network_resource_utilization: NotRequired[
        "capo_cost_explorer.types.network_resource_utilization.NetworkResourceUtilization"
    ]
    """<p>The network field that contains a list of network metrics that are associated with the current instance. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EC2ResourceUtilization:
    out: EC2ResourceUtilization = {}  # type: ignore[typeddict-item]
    if data.get("MaxCpuUtilizationPercentage") is not None:
        out["max_cpu_utilization_percentage"] = data["MaxCpuUtilizationPercentage"]
    if data.get("MaxMemoryUtilizationPercentage") is not None:
        out["max_memory_utilization_percentage"] = data[
            "MaxMemoryUtilizationPercentage"
        ]
    if data.get("MaxStorageUtilizationPercentage") is not None:
        out["max_storage_utilization_percentage"] = data[
            "MaxStorageUtilizationPercentage"
        ]
    if data.get("EBSResourceUtilization") is not None:
        import capo_cost_explorer.types.ebs_resource_utilization

        out["ebs_resource_utilization"] = (
            capo_cost_explorer.types.ebs_resource_utilization._deserialize_aws_json_1_1(
                data["EBSResourceUtilization"]
            )
        )
    if data.get("DiskResourceUtilization") is not None:
        import capo_cost_explorer.types.disk_resource_utilization

        out["disk_resource_utilization"] = (
            capo_cost_explorer.types.disk_resource_utilization._deserialize_aws_json_1_1(
                data["DiskResourceUtilization"]
            )
        )
    if data.get("NetworkResourceUtilization") is not None:
        import capo_cost_explorer.types.network_resource_utilization

        out["network_resource_utilization"] = (
            capo_cost_explorer.types.network_resource_utilization._deserialize_aws_json_1_1(
                data["NetworkResourceUtilization"]
            )
        )
    return out
