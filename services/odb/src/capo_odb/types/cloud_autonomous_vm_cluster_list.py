"""Generated from Smithy shape ``com.amazonaws.odb#CloudAutonomousVmClusterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.cloud_autonomous_vm_cluster_summary

CloudAutonomousVmClusterList: TypeAlias = list[
    "capo_odb.types.cloud_autonomous_vm_cluster_summary.CloudAutonomousVmClusterSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CloudAutonomousVmClusterList:
    import capo_odb.types.cloud_autonomous_vm_cluster_summary

    out: CloudAutonomousVmClusterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_odb.types.cloud_autonomous_vm_cluster_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
