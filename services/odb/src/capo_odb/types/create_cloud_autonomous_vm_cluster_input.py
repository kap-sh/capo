"""Generated from Smithy shape ``com.amazonaws.odb#CreateCloudAutonomousVmClusterInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.general_input_string
    import capo_odb.types.license_model
    import capo_odb.types.maintenance_window
    import capo_odb.types.request_tag_map
    import capo_odb.types.resource_display_name
    import capo_odb.types.resource_id_or_arn
    import capo_odb.types.string_list


class CreateCloudAutonomousVmClusterInput(TypedDict, closed=True):
    cloud_exadata_infrastructure_id: "capo_odb.types.resource_id_or_arn.ResourceIdOrArn"
    """<p>The unique identifier of the Exadata infrastructure where the VM cluster will be created.</p>"""
    odb_network_id: "capo_odb.types.resource_id_or_arn.ResourceIdOrArn"
    """<p>The unique identifier of the ODB network to be used for the VM cluster.</p>"""
    display_name: "capo_odb.types.resource_display_name.ResourceDisplayName"
    """<p>The display name for the Autonomous VM cluster. The name does not need to be unique.</p>"""
    client_token: NotRequired["capo_odb.types.general_input_string.GeneralInputString"]
    """<p>A client-provided token to ensure idempotency of the request.</p>"""
    autonomous_data_storage_size_in_t_bs: "float"
    """<p>The data disk group size to be allocated for Autonomous Databases, in terabytes (TB).</p>"""
    cpu_core_count_per_node: "int"
    """<p>The number of CPU cores to be enabled per VM cluster node.</p>"""
    db_servers: NotRequired["capo_odb.types.string_list.StringList"]
    """<p>The list of database servers to be used for the Autonomous VM cluster.</p>"""
    description: NotRequired["str"]
    """<p>A user-provided description of the Autonomous VM cluster.</p>"""
    is_mtls_enabled_vm_cluster: NotRequired["bool"]
    """<p>Specifies whether to enable mutual TLS (mTLS) authentication for the Autonomous VM cluster.</p>"""
    license_model: NotRequired["capo_odb.types.license_model.LicenseModel"]
    """<p>The Oracle license model to apply to the Autonomous VM cluster.</p>"""
    maintenance_window: NotRequired[
        "capo_odb.types.maintenance_window.MaintenanceWindow"
    ]
    """<p>The scheduling details for the maintenance window. Patching and system updates take place during the maintenance window.</p>"""
    memory_per_oracle_compute_unit_in_g_bs: "int"
    """<p>The amount of memory to be allocated per OCPU, in GB.</p>"""
    scan_listener_port_non_tls: NotRequired["int"]
    """<p>The SCAN listener port for non-TLS (TCP) protocol.</p>"""
    scan_listener_port_tls: NotRequired["int"]
    """<p>The SCAN listener port for TLS (TCP) protocol.</p>"""
    tags: NotRequired["capo_odb.types.request_tag_map.RequestTagMap"]
    """<p>Free-form tags for this resource. Each tag is a key-value pair with no predefined name, type, or namespace.</p>"""
    time_zone: NotRequired["str"]
    """<p>The time zone to use for the Autonomous VM cluster.</p>"""
    total_container_databases: "int"
    """<p>The total number of Autonomous CDBs that you can create in the Autonomous VM cluster.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateCloudAutonomousVmClusterInput) -> dict:
    out: dict = {}
    out["cloudExadataInfrastructureId"] = value["cloud_exadata_infrastructure_id"]
    out["odbNetworkId"] = value["odb_network_id"]
    out["displayName"] = value["display_name"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["autonomousDataStorageSizeInTBs"] = (
        "NaN"
        if value["autonomous_data_storage_size_in_t_bs"]
        != value["autonomous_data_storage_size_in_t_bs"]
        else "Infinity"
        if value["autonomous_data_storage_size_in_t_bs"] == float("inf")
        else "-Infinity"
        if value["autonomous_data_storage_size_in_t_bs"] == float("-inf")
        else value["autonomous_data_storage_size_in_t_bs"]
    )
    out["cpuCoreCountPerNode"] = value["cpu_core_count_per_node"]
    if "db_servers" in value:
        import capo_odb.types.string_list

        out["dbServers"] = capo_odb.types.string_list._serialize_aws_json_1_0(
            value["db_servers"]
        )
    if "description" in value:
        out["description"] = value["description"]
    if "is_mtls_enabled_vm_cluster" in value:
        out["isMtlsEnabledVmCluster"] = value["is_mtls_enabled_vm_cluster"]
    if "license_model" in value:
        import capo_odb.types.license_model

        out["licenseModel"] = capo_odb.types.license_model._serialize_aws_json_1_0(
            value["license_model"]
        )
    if "maintenance_window" in value:
        import capo_odb.types.maintenance_window

        out["maintenanceWindow"] = (
            capo_odb.types.maintenance_window._serialize_aws_json_1_0(
                value["maintenance_window"]
            )
        )
    out["memoryPerOracleComputeUnitInGBs"] = value[
        "memory_per_oracle_compute_unit_in_g_bs"
    ]
    if "scan_listener_port_non_tls" in value:
        out["scanListenerPortNonTls"] = value["scan_listener_port_non_tls"]
    if "scan_listener_port_tls" in value:
        out["scanListenerPortTls"] = value["scan_listener_port_tls"]
    if "tags" in value:
        import capo_odb.types.request_tag_map

        out["tags"] = capo_odb.types.request_tag_map._serialize_aws_json_1_0(
            value["tags"]
        )
    if "time_zone" in value:
        out["timeZone"] = value["time_zone"]
    out["totalContainerDatabases"] = value["total_container_databases"]
    return out
