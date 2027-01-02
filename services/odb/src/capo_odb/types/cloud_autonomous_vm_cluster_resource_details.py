"""Generated from Smithy shape ``com.amazonaws.odb#CloudAutonomousVmClusterResourceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.resource_id


class CloudAutonomousVmClusterResourceDetails(TypedDict, closed=True):
    cloud_autonomous_vm_cluster_id: NotRequired["capo_odb.types.resource_id.ResourceId"]
    """<p>The unique identifier of the Autonomous VM cluster.</p>"""
    unallocated_adb_storage_in_t_bs: NotRequired["float"]
    """<p>The amount of unallocated Autonomous Database storage in the Autonomous VM cluster, in terabytes.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CloudAutonomousVmClusterResourceDetails:
    out: CloudAutonomousVmClusterResourceDetails = {}  # type: ignore[typeddict-item]
    if data.get("cloudAutonomousVmClusterId") is not None:
        out["cloud_autonomous_vm_cluster_id"] = data["cloudAutonomousVmClusterId"]
    if data.get("unallocatedAdbStorageInTBs") is not None:
        out["unallocated_adb_storage_in_t_bs"] = float(
            data["unallocatedAdbStorageInTBs"]
        )
    return out
