"""Generated from Smithy shape ``com.amazonaws.odb#DbNode``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_odb.types.db_node_maintenance_type
    import capo_odb.types.db_node_resource_status
    import capo_odb.types.resource_arn
    import capo_odb.types.resource_id


class DbNode(TypedDict, closed=True):
    db_node_id: NotRequired["capo_odb.types.resource_id.ResourceId"]
    """<p>The unique identifier of the DB node.</p>"""
    db_node_arn: NotRequired["capo_odb.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the DB node.</p>"""
    status: NotRequired["capo_odb.types.db_node_resource_status.DbNodeResourceStatus"]
    """<p>The current status of the DB node.</p>"""
    status_reason: NotRequired["str"]
    """<p>Additional information about the status of the DB node.</p>"""
    additional_details: NotRequired["str"]
    """<p>Additional information about the planned maintenance.</p>"""
    backup_ip_id: NotRequired["str"]
    """<p>The Oracle Cloud ID (OCID) of the backup IP address that's associated with the DB node.</p>"""
    backup_vnic2_id: NotRequired["str"]
    """<p>The OCID of the second backup VNIC.</p>"""
    backup_vnic_id: NotRequired["str"]
    """<p>The OCID of the backup VNIC.</p>"""
    cpu_core_count: NotRequired["int"]
    """<p>Number of CPU cores enabled on the DB node.</p>"""
    db_node_storage_size_in_g_bs: NotRequired["int"]
    """<p>The amount of local node storage, in gigabytes (GB), that's allocated on the DB node.</p>"""
    db_server_id: NotRequired["capo_odb.types.resource_id.ResourceId"]
    """<p>The unique identifier of the Db server that is associated with the DB node.</p>"""
    db_system_id: NotRequired["str"]
    """<p>The OCID of the DB system.</p>"""
    fault_domain: NotRequired["str"]
    """<p>The name of the fault domain the instance is contained in.</p>"""
    host_ip_id: NotRequired["str"]
    """<p>The OCID of the host IP address that's associated with the DB node.</p>"""
    hostname: NotRequired["str"]
    """<p>The host name for the DB node.</p>"""
    ocid: NotRequired["str"]
    """<p>The OCID of the DB node.</p>"""
    oci_resource_anchor_name: NotRequired["str"]
    """<p>The name of the OCI resource anchor for the DB node.</p>"""
    maintenance_type: NotRequired[
        "capo_odb.types.db_node_maintenance_type.DbNodeMaintenanceType"
    ]
    """<p>The type of database node maintenance. Either <code>VMDB_REBOOT_MIGRATION</code> or <code>EXADBXS_REBOOT_MIGRATION</code>.</p>"""
    memory_size_in_g_bs: NotRequired["int"]
    """<p>The allocated memory in GBs on the DB node.</p>"""
    software_storage_size_in_gb: NotRequired["int"]
    """<p>The size (in GB) of the block storage volume allocation for the DB system. </p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the DB node was created.</p>"""
    time_maintenance_window_end: NotRequired["str"]
    """<p>End date and time of maintenance window.</p>"""
    time_maintenance_window_start: NotRequired["str"]
    """<p>Start date and time of maintenance window.</p>"""
    total_cpu_core_count: NotRequired["int"]
    """<p>The total number of CPU cores reserved on the DB node.</p>"""
    vnic2_id: NotRequired["str"]
    """<p>The OCID of the second VNIC.</p>"""
    vnic_id: NotRequired["str"]
    """<p>The OCID of the VNIC.</p>"""
    private_ip_address: NotRequired["str"]
    """<p>The private IP address assigned to the DB node.</p>"""
    floating_ip_address: NotRequired["str"]
    """<p>The floating IP address assigned to the DB node.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DbNode:
    out: DbNode = {}  # type: ignore[typeddict-item]
    if data.get("dbNodeId") is not None:
        out["db_node_id"] = data["dbNodeId"]
    if data.get("dbNodeArn") is not None:
        out["db_node_arn"] = data["dbNodeArn"]
    if data.get("status") is not None:
        import capo_odb.types.db_node_resource_status

        out["status"] = (
            capo_odb.types.db_node_resource_status._deserialize_aws_json_1_0(
                data["status"]
            )
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("additionalDetails") is not None:
        out["additional_details"] = data["additionalDetails"]
    if data.get("backupIpId") is not None:
        out["backup_ip_id"] = data["backupIpId"]
    if data.get("backupVnic2Id") is not None:
        out["backup_vnic2_id"] = data["backupVnic2Id"]
    if data.get("backupVnicId") is not None:
        out["backup_vnic_id"] = data["backupVnicId"]
    if data.get("cpuCoreCount") is not None:
        out["cpu_core_count"] = data["cpuCoreCount"]
    if data.get("dbNodeStorageSizeInGBs") is not None:
        out["db_node_storage_size_in_g_bs"] = data["dbNodeStorageSizeInGBs"]
    if data.get("dbServerId") is not None:
        out["db_server_id"] = data["dbServerId"]
    if data.get("dbSystemId") is not None:
        out["db_system_id"] = data["dbSystemId"]
    if data.get("faultDomain") is not None:
        out["fault_domain"] = data["faultDomain"]
    if data.get("hostIpId") is not None:
        out["host_ip_id"] = data["hostIpId"]
    if data.get("hostname") is not None:
        out["hostname"] = data["hostname"]
    if data.get("ocid") is not None:
        out["ocid"] = data["ocid"]
    if data.get("ociResourceAnchorName") is not None:
        out["oci_resource_anchor_name"] = data["ociResourceAnchorName"]
    if data.get("maintenanceType") is not None:
        import capo_odb.types.db_node_maintenance_type

        out["maintenance_type"] = (
            capo_odb.types.db_node_maintenance_type._deserialize_aws_json_1_0(
                data["maintenanceType"]
            )
        )
    if data.get("memorySizeInGBs") is not None:
        out["memory_size_in_g_bs"] = data["memorySizeInGBs"]
    if data.get("softwareStorageSizeInGB") is not None:
        out["software_storage_size_in_gb"] = data["softwareStorageSizeInGB"]
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    if data.get("timeMaintenanceWindowEnd") is not None:
        out["time_maintenance_window_end"] = data["timeMaintenanceWindowEnd"]
    if data.get("timeMaintenanceWindowStart") is not None:
        out["time_maintenance_window_start"] = data["timeMaintenanceWindowStart"]
    if data.get("totalCpuCoreCount") is not None:
        out["total_cpu_core_count"] = data["totalCpuCoreCount"]
    if data.get("vnic2Id") is not None:
        out["vnic2_id"] = data["vnic2Id"]
    if data.get("vnicId") is not None:
        out["vnic_id"] = data["vnicId"]
    if data.get("privateIpAddress") is not None:
        out["private_ip_address"] = data["privateIpAddress"]
    if data.get("floatingIpAddress") is not None:
        out["floating_ip_address"] = data["floatingIpAddress"]
    return out
