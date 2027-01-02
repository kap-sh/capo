"""Generated from Smithy shape ``com.amazonaws.odb#DbServer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_odb.types.compute_model
    import capo_odb.types.db_server_patching_details
    import capo_odb.types.resource_id
    import capo_odb.types.resource_status
    import capo_odb.types.string_list


class DbServer(TypedDict, closed=True):
    db_server_id: NotRequired["capo_odb.types.resource_id.ResourceId"]
    """<p>The unique identifier for the database server.</p>"""
    status: NotRequired["capo_odb.types.resource_status.ResourceStatus"]
    """<p>The current status of the database server.</p>"""
    status_reason: NotRequired["str"]
    """<p>Additional information about the current status of the database server.</p>"""
    cpu_core_count: NotRequired["int"]
    """<p>The number of CPU cores enabled on the database server.</p>"""
    db_node_storage_size_in_g_bs: NotRequired["int"]
    """<p>The allocated local node storage in GBs on the database server.</p>"""
    db_server_patching_details: NotRequired[
        "capo_odb.types.db_server_patching_details.DbServerPatchingDetails"
    ]
    """<p>The scheduling details for the quarterly maintenance window. Patching and system updates take place during the maintenance window.</p>"""
    display_name: NotRequired["str"]
    """<p>The user-friendly name of the database server.</p>"""
    exadata_infrastructure_id: NotRequired["str"]
    """<p>The ID of the Exadata infrastructure the database server belongs to.</p>"""
    ocid: NotRequired["str"]
    """<p>The OCID of the database server.</p>"""
    oci_resource_anchor_name: NotRequired["str"]
    """<p>The name of the OCI resource anchor for the database server.</p>"""
    max_cpu_count: NotRequired["int"]
    """<p>The total number of CPU cores available.</p>"""
    max_db_node_storage_in_g_bs: NotRequired["int"]
    """<p>The total local node storage available in GBs.</p>"""
    max_memory_in_g_bs: NotRequired["int"]
    """<p>The total memory available in GBs.</p>"""
    memory_size_in_g_bs: NotRequired["int"]
    """<p>The allocated memory in GBs on the database server.</p>"""
    shape: NotRequired["str"]
    """<p>The shape of the database server. The shape determines the amount of CPU, storage, and memory resources available.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the database server was created.</p>"""
    vm_cluster_ids: NotRequired["capo_odb.types.string_list.StringList"]
    """<p>The OCID of the VM clusters that are associated with the database server.</p>"""
    compute_model: NotRequired["capo_odb.types.compute_model.ComputeModel"]
    """<p>The compute model of the database server (ECPU or OCPU).</p>"""
    autonomous_vm_cluster_ids: NotRequired["capo_odb.types.string_list.StringList"]
    """<p>The list of identifiers for the Autonomous VM clusters associated with this database server.</p>"""
    autonomous_virtual_machine_ids: NotRequired["capo_odb.types.string_list.StringList"]
    """<p>The list of unique identifiers for the Autonomous VMs associated with this database server.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DbServer:
    out: DbServer = {}  # type: ignore[typeddict-item]
    if data.get("dbServerId") is not None:
        out["db_server_id"] = data["dbServerId"]
    if data.get("status") is not None:
        import capo_odb.types.resource_status

        out["status"] = capo_odb.types.resource_status._deserialize_aws_json_1_0(
            data["status"]
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("cpuCoreCount") is not None:
        out["cpu_core_count"] = data["cpuCoreCount"]
    if data.get("dbNodeStorageSizeInGBs") is not None:
        out["db_node_storage_size_in_g_bs"] = data["dbNodeStorageSizeInGBs"]
    if data.get("dbServerPatchingDetails") is not None:
        import capo_odb.types.db_server_patching_details

        out["db_server_patching_details"] = (
            capo_odb.types.db_server_patching_details._deserialize_aws_json_1_0(
                data["dbServerPatchingDetails"]
            )
        )
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("exadataInfrastructureId") is not None:
        out["exadata_infrastructure_id"] = data["exadataInfrastructureId"]
    if data.get("ocid") is not None:
        out["ocid"] = data["ocid"]
    if data.get("ociResourceAnchorName") is not None:
        out["oci_resource_anchor_name"] = data["ociResourceAnchorName"]
    if data.get("maxCpuCount") is not None:
        out["max_cpu_count"] = data["maxCpuCount"]
    if data.get("maxDbNodeStorageInGBs") is not None:
        out["max_db_node_storage_in_g_bs"] = data["maxDbNodeStorageInGBs"]
    if data.get("maxMemoryInGBs") is not None:
        out["max_memory_in_g_bs"] = data["maxMemoryInGBs"]
    if data.get("memorySizeInGBs") is not None:
        out["memory_size_in_g_bs"] = data["memorySizeInGBs"]
    if data.get("shape") is not None:
        out["shape"] = data["shape"]
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    if data.get("vmClusterIds") is not None:
        import capo_odb.types.string_list

        out["vm_cluster_ids"] = capo_odb.types.string_list._deserialize_aws_json_1_0(
            data["vmClusterIds"]
        )
    if data.get("computeModel") is not None:
        import capo_odb.types.compute_model

        out["compute_model"] = capo_odb.types.compute_model._deserialize_aws_json_1_0(
            data["computeModel"]
        )
    if data.get("autonomousVmClusterIds") is not None:
        import capo_odb.types.string_list

        out["autonomous_vm_cluster_ids"] = (
            capo_odb.types.string_list._deserialize_aws_json_1_0(
                data["autonomousVmClusterIds"]
            )
        )
    if data.get("autonomousVirtualMachineIds") is not None:
        import capo_odb.types.string_list

        out["autonomous_virtual_machine_ids"] = (
            capo_odb.types.string_list._deserialize_aws_json_1_0(
                data["autonomousVirtualMachineIds"]
            )
        )
    return out
