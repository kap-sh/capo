"""Generated from Smithy shape ``com.amazonaws.odb#AutonomousVirtualMachineSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.resource_id
    import capo_odb.types.resource_status


class AutonomousVirtualMachineSummary(TypedDict, closed=True):
    autonomous_virtual_machine_id: NotRequired["capo_odb.types.resource_id.ResourceId"]
    """<p>The unique identifier of the Autonomous VM.</p>"""
    status: NotRequired["capo_odb.types.resource_status.ResourceStatus"]
    """<p>The current status of the Autonomous VM.</p>"""
    status_reason: NotRequired["str"]
    """<p>Additional information about the current status of the Autonomous VM, if applicable.</p>"""
    vm_name: NotRequired["str"]
    """<p>The name of the Autonomous VM.</p>"""
    db_server_id: NotRequired["capo_odb.types.resource_id.ResourceId"]
    """<p>The unique identifier of the database server hosting this Autonomous VM.</p>"""
    db_server_display_name: NotRequired["str"]
    """<p>The display name of the database server hosting this Autonomous VM.</p>"""
    cpu_core_count: NotRequired["int"]
    """<p>The number of CPU cores allocated to this Autonomous VM.</p>"""
    memory_size_in_g_bs: NotRequired["int"]
    """<p>The amount of memory allocated to this Autonomous VM, in gigabytes (GB).</p>"""
    db_node_storage_size_in_g_bs: NotRequired["int"]
    """<p>The amount of storage allocated to this Autonomous Virtual Machine, in gigabytes (GB).</p>"""
    client_ip_address: NotRequired["str"]
    """<p>The IP address used by clients to connect to this Autonomous VM.</p>"""
    cloud_autonomous_vm_cluster_id: NotRequired["str"]
    """<p>The unique identifier of the Autonomous VM cluster containing this Autonomous VM.</p>"""
    ocid: NotRequired["str"]
    """<p>The Oracle Cloud Identifier (OCID) of the Autonomous VM.</p>"""
    oci_resource_anchor_name: NotRequired["str"]
    """<p>The name of the Oracle Cloud Infrastructure (OCI) resource anchor associated with this Autonomous VM.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AutonomousVirtualMachineSummary:
    out: AutonomousVirtualMachineSummary = {}  # type: ignore[typeddict-item]
    if data.get("autonomousVirtualMachineId") is not None:
        out["autonomous_virtual_machine_id"] = data["autonomousVirtualMachineId"]
    if data.get("status") is not None:
        import capo_odb.types.resource_status

        out["status"] = capo_odb.types.resource_status._deserialize_aws_json_1_0(
            data["status"]
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("vmName") is not None:
        out["vm_name"] = data["vmName"]
    if data.get("dbServerId") is not None:
        out["db_server_id"] = data["dbServerId"]
    if data.get("dbServerDisplayName") is not None:
        out["db_server_display_name"] = data["dbServerDisplayName"]
    if data.get("cpuCoreCount") is not None:
        out["cpu_core_count"] = data["cpuCoreCount"]
    if data.get("memorySizeInGBs") is not None:
        out["memory_size_in_g_bs"] = data["memorySizeInGBs"]
    if data.get("dbNodeStorageSizeInGBs") is not None:
        out["db_node_storage_size_in_g_bs"] = data["dbNodeStorageSizeInGBs"]
    if data.get("clientIpAddress") is not None:
        out["client_ip_address"] = data["clientIpAddress"]
    if data.get("cloudAutonomousVmClusterId") is not None:
        out["cloud_autonomous_vm_cluster_id"] = data["cloudAutonomousVmClusterId"]
    if data.get("ocid") is not None:
        out["ocid"] = data["ocid"]
    if data.get("ociResourceAnchorName") is not None:
        out["oci_resource_anchor_name"] = data["ociResourceAnchorName"]
    return out
