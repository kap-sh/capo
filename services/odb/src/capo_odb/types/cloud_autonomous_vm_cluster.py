"""Generated from Smithy shape ``com.amazonaws.odb#CloudAutonomousVmCluster``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_odb.types.compute_model
    import capo_odb.types.iam_role_list
    import capo_odb.types.license_model
    import capo_odb.types.maintenance_window
    import capo_odb.types.resource_arn
    import capo_odb.types.resource_display_name
    import capo_odb.types.resource_id
    import capo_odb.types.resource_id_or_arn
    import capo_odb.types.resource_status
    import capo_odb.types.string_list


class CloudAutonomousVmCluster(TypedDict, closed=True):
    cloud_autonomous_vm_cluster_id: "capo_odb.types.resource_id.ResourceId"
    """<p>The unique identifier of the Autonomous VM cluster.</p>"""
    cloud_autonomous_vm_cluster_arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) for the Autonomous VM cluster.</p>"""
    odb_network_id: NotRequired["capo_odb.types.resource_id_or_arn.ResourceIdOrArn"]
    """<p>The unique identifier of the ODB network associated with this Autonomous VM cluster.</p>"""
    odb_network_arn: NotRequired["capo_odb.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the ODB network associated with this Autonomous VM cluster.</p>"""
    oci_resource_anchor_name: NotRequired["str"]
    """<p>The name of the OCI resource anchor associated with this Autonomous VM cluster.</p>"""
    percent_progress: NotRequired["float"]
    """<p>The progress of the current operation on the Autonomous VM cluster, as a percentage.</p>"""
    display_name: NotRequired[
        "capo_odb.types.resource_display_name.ResourceDisplayName"
    ]
    """<p>The display name of the Autonomous VM cluster.</p>"""
    status: NotRequired["capo_odb.types.resource_status.ResourceStatus"]
    """<p>The current state of the Autonomous VM cluster. Possible values include <code>CREATING</code>, <code>AVAILABLE</code>, <code>UPDATING</code>, <code>DELETING</code>, <code>DELETED</code>, <code>FAILED</code>.</p>"""
    status_reason: NotRequired["str"]
    """<p>Additional information about the current status of the Autonomous VM cluster.</p>"""
    cloud_exadata_infrastructure_id: NotRequired[
        "capo_odb.types.resource_id_or_arn.ResourceIdOrArn"
    ]
    """<p>The unique identifier of the Cloud Exadata Infrastructure containing this Autonomous VM cluster.</p>"""
    cloud_exadata_infrastructure_arn: NotRequired[
        "capo_odb.types.resource_arn.ResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the Cloud Exadata Infrastructure containing this Autonomous VM cluster.</p>"""
    autonomous_data_storage_percentage: NotRequired["float"]
    """<p>The percentage of data storage currently in use for Autonomous Databases in the Autonomous VM cluster.</p>"""
    autonomous_data_storage_size_in_t_bs: NotRequired["float"]
    """<p>The data storage size allocated for Autonomous Databases in the Autonomous VM cluster, in TB.</p>"""
    available_autonomous_data_storage_size_in_t_bs: NotRequired["float"]
    """<p>The available data storage space for Autonomous Databases in the Autonomous VM cluster, in TB.</p>"""
    available_container_databases: NotRequired["int"]
    """<p>The number of Autonomous CDBs that you can create with the currently available storage.</p>"""
    available_cpus: NotRequired["float"]
    """<p>The number of CPU cores available for allocation to Autonomous Databases.</p>"""
    compute_model: NotRequired["capo_odb.types.compute_model.ComputeModel"]
    """<p>The compute model of the Autonomous VM cluster: ECPU or OCPU.</p>"""
    cpu_core_count: NotRequired["int"]
    """<p>The total number of CPU cores in the Autonomous VM cluster.</p>"""
    cpu_core_count_per_node: NotRequired["int"]
    """<p>The number of CPU cores enabled per node in the Autonomous VM cluster.</p>"""
    cpu_percentage: NotRequired["float"]
    """<p>The percentage of total CPU cores currently in use in the Autonomous VM cluster.</p>"""
    data_storage_size_in_g_bs: NotRequired["float"]
    """<p>The total data storage allocated to the Autonomous VM cluster, in GB.</p>"""
    data_storage_size_in_t_bs: NotRequired["float"]
    """<p>The total data storage allocated to the Autonomous VM cluster, in TB.</p>"""
    db_node_storage_size_in_g_bs: NotRequired["int"]
    """<p>The local node storage allocated to the Autonomous VM cluster, in gigabytes (GB).</p>"""
    db_servers: NotRequired["capo_odb.types.string_list.StringList"]
    """<p>The list of database servers associated with the Autonomous VM cluster.</p>"""
    description: NotRequired["str"]
    """<p>The user-provided description of the Autonomous VM cluster.</p>"""
    domain: NotRequired["str"]
    """<p>The domain name for the Autonomous VM cluster.</p>"""
    exadata_storage_in_t_bs_lowest_scaled_value: NotRequired["float"]
    """<p>The minimum value to which you can scale down the Exadata storage, in TB.</p>"""
    hostname: NotRequired["str"]
    """<p>The hostname for the Autonomous VM cluster.</p>"""
    ocid: NotRequired["str"]
    """<p>The Oracle Cloud Identifier (OCID) of the Autonomous VM cluster.</p>"""
    oci_url: NotRequired["str"]
    """<p>The URL for accessing the OCI console page for this Autonomous VM cluster.</p>"""
    is_mtls_enabled_vm_cluster: NotRequired["bool"]
    """<p>Indicates whether mutual TLS (mTLS) authentication is enabled for the Autonomous VM cluster.</p>"""
    license_model: NotRequired["capo_odb.types.license_model.LicenseModel"]
    """<p>The Oracle license model that applies to the Autonomous VM cluster.</p>"""
    maintenance_window: NotRequired[
        "capo_odb.types.maintenance_window.MaintenanceWindow"
    ]
    """<p>The scheduling details for the maintenance window. Patching and system updates take place during the maintenance window.</p>"""
    max_acds_lowest_scaled_value: NotRequired["int"]
    """<p>The minimum value to which you can scale down the maximum number of Autonomous CDBs.</p>"""
    memory_per_oracle_compute_unit_in_g_bs: NotRequired["int"]
    """<p>The amount of memory allocated per Oracle Compute Unit, in GB.</p>"""
    memory_size_in_g_bs: NotRequired["int"]
    """<p>The total amount of memory allocated to the Autonomous VM cluster, in gigabytes (GB).</p>"""
    node_count: NotRequired["int"]
    """<p>The number of database server nodes in the Autonomous VM cluster.</p>"""
    non_provisionable_autonomous_container_databases: NotRequired["int"]
    """<p>The number of Autonomous CDBs that can't be provisioned because of resource constraints.</p>"""
    ocpus_lowest_scaled_value: NotRequired["int"]
    """<p>The minimum value to which you can scale down the number of CPU cores.</p>"""
    provisionable_autonomous_container_databases: NotRequired["int"]
    """<p>The number of Autonomous CDBs that can be provisioned in the Autonomous VM cluster.</p>"""
    provisioned_autonomous_container_databases: NotRequired["int"]
    """<p>The number of Autonomous CDBs currently provisioned in the Autonomous VM cluster.</p>"""
    provisioned_cpus: NotRequired["float"]
    """<p>The number of CPU cores currently provisioned in the Autonomous VM cluster.</p>"""
    reclaimable_cpus: NotRequired["float"]
    """<p>The number of CPU cores that can be reclaimed from terminated or scaled-down Autonomous Databases.</p>"""
    reserved_cpus: NotRequired["float"]
    """<p>The number of CPU cores reserved for system operations and redundancy.</p>"""
    scan_listener_port_non_tls: NotRequired["int"]
    """<p>The SCAN listener port for non-TLS (TCP) protocol. The default is 1521.</p>"""
    scan_listener_port_tls: NotRequired["int"]
    """<p>The SCAN listener port for TLS (TCP) protocol. The default is 2484.</p>"""
    shape: NotRequired["str"]
    """<p>The shape of the Exadata infrastructure for the Autonomous VM cluster.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the Autonomous VM cluster was created.</p>"""
    time_database_ssl_certificate_expires: NotRequired["datetime.datetime"]
    """<p>The expiration date and time of the database SSL certificate.</p>"""
    time_ords_certificate_expires: NotRequired["datetime.datetime"]
    """<p>The expiration date and time of the Oracle REST Data Services (ORDS) certificate.</p>"""
    time_zone: NotRequired["str"]
    """<p>The time zone of the Autonomous VM cluster.</p>"""
    total_container_databases: NotRequired["int"]
    """<p>The total number of Autonomous Container Databases that can be created with the allocated local storage.</p>"""
    iam_roles: NotRequired["capo_odb.types.iam_role_list.IamRoleList"]
    """<p>The Amazon Web Services Identity and Access Management (IAM) service roles associated with the Autonomous VM cluster.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CloudAutonomousVmCluster:
    out: CloudAutonomousVmCluster = {}  # type: ignore[typeddict-item]
    if data.get("cloudAutonomousVmClusterId") is not None:
        out["cloud_autonomous_vm_cluster_id"] = data["cloudAutonomousVmClusterId"]
    else:
        out["cloud_autonomous_vm_cluster_id"] = ""
    if data.get("cloudAutonomousVmClusterArn") is not None:
        out["cloud_autonomous_vm_cluster_arn"] = data["cloudAutonomousVmClusterArn"]
    if data.get("odbNetworkId") is not None:
        out["odb_network_id"] = data["odbNetworkId"]
    if data.get("odbNetworkArn") is not None:
        out["odb_network_arn"] = data["odbNetworkArn"]
    if data.get("ociResourceAnchorName") is not None:
        out["oci_resource_anchor_name"] = data["ociResourceAnchorName"]
    if data.get("percentProgress") is not None:
        out["percent_progress"] = float(data["percentProgress"])
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("status") is not None:
        import capo_odb.types.resource_status

        out["status"] = capo_odb.types.resource_status._deserialize_aws_json_1_0(
            data["status"]
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("cloudExadataInfrastructureId") is not None:
        out["cloud_exadata_infrastructure_id"] = data["cloudExadataInfrastructureId"]
    if data.get("cloudExadataInfrastructureArn") is not None:
        out["cloud_exadata_infrastructure_arn"] = data["cloudExadataInfrastructureArn"]
    if data.get("autonomousDataStoragePercentage") is not None:
        out["autonomous_data_storage_percentage"] = float(
            data["autonomousDataStoragePercentage"]
        )
    if data.get("autonomousDataStorageSizeInTBs") is not None:
        out["autonomous_data_storage_size_in_t_bs"] = float(
            data["autonomousDataStorageSizeInTBs"]
        )
    if data.get("availableAutonomousDataStorageSizeInTBs") is not None:
        out["available_autonomous_data_storage_size_in_t_bs"] = float(
            data["availableAutonomousDataStorageSizeInTBs"]
        )
    if data.get("availableContainerDatabases") is not None:
        out["available_container_databases"] = data["availableContainerDatabases"]
    if data.get("availableCpus") is not None:
        out["available_cpus"] = float(data["availableCpus"])
    if data.get("computeModel") is not None:
        import capo_odb.types.compute_model

        out["compute_model"] = capo_odb.types.compute_model._deserialize_aws_json_1_0(
            data["computeModel"]
        )
    if data.get("cpuCoreCount") is not None:
        out["cpu_core_count"] = data["cpuCoreCount"]
    if data.get("cpuCoreCountPerNode") is not None:
        out["cpu_core_count_per_node"] = data["cpuCoreCountPerNode"]
    if data.get("cpuPercentage") is not None:
        out["cpu_percentage"] = float(data["cpuPercentage"])
    if data.get("dataStorageSizeInGBs") is not None:
        out["data_storage_size_in_g_bs"] = float(data["dataStorageSizeInGBs"])
    if data.get("dataStorageSizeInTBs") is not None:
        out["data_storage_size_in_t_bs"] = float(data["dataStorageSizeInTBs"])
    if data.get("dbNodeStorageSizeInGBs") is not None:
        out["db_node_storage_size_in_g_bs"] = data["dbNodeStorageSizeInGBs"]
    if data.get("dbServers") is not None:
        import capo_odb.types.string_list

        out["db_servers"] = capo_odb.types.string_list._deserialize_aws_json_1_0(
            data["dbServers"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("domain") is not None:
        out["domain"] = data["domain"]
    if data.get("exadataStorageInTBsLowestScaledValue") is not None:
        out["exadata_storage_in_t_bs_lowest_scaled_value"] = float(
            data["exadataStorageInTBsLowestScaledValue"]
        )
    if data.get("hostname") is not None:
        out["hostname"] = data["hostname"]
    if data.get("ocid") is not None:
        out["ocid"] = data["ocid"]
    if data.get("ociUrl") is not None:
        out["oci_url"] = data["ociUrl"]
    if data.get("isMtlsEnabledVmCluster") is not None:
        out["is_mtls_enabled_vm_cluster"] = data["isMtlsEnabledVmCluster"]
    if data.get("licenseModel") is not None:
        import capo_odb.types.license_model

        out["license_model"] = capo_odb.types.license_model._deserialize_aws_json_1_0(
            data["licenseModel"]
        )
    if data.get("maintenanceWindow") is not None:
        import capo_odb.types.maintenance_window

        out["maintenance_window"] = (
            capo_odb.types.maintenance_window._deserialize_aws_json_1_0(
                data["maintenanceWindow"]
            )
        )
    if data.get("maxAcdsLowestScaledValue") is not None:
        out["max_acds_lowest_scaled_value"] = data["maxAcdsLowestScaledValue"]
    if data.get("memoryPerOracleComputeUnitInGBs") is not None:
        out["memory_per_oracle_compute_unit_in_g_bs"] = data[
            "memoryPerOracleComputeUnitInGBs"
        ]
    if data.get("memorySizeInGBs") is not None:
        out["memory_size_in_g_bs"] = data["memorySizeInGBs"]
    if data.get("nodeCount") is not None:
        out["node_count"] = data["nodeCount"]
    if data.get("nonProvisionableAutonomousContainerDatabases") is not None:
        out["non_provisionable_autonomous_container_databases"] = data[
            "nonProvisionableAutonomousContainerDatabases"
        ]
    if data.get("ocpusLowestScaledValue") is not None:
        out["ocpus_lowest_scaled_value"] = data["ocpusLowestScaledValue"]
    if data.get("provisionableAutonomousContainerDatabases") is not None:
        out["provisionable_autonomous_container_databases"] = data[
            "provisionableAutonomousContainerDatabases"
        ]
    if data.get("provisionedAutonomousContainerDatabases") is not None:
        out["provisioned_autonomous_container_databases"] = data[
            "provisionedAutonomousContainerDatabases"
        ]
    if data.get("provisionedCpus") is not None:
        out["provisioned_cpus"] = float(data["provisionedCpus"])
    if data.get("reclaimableCpus") is not None:
        out["reclaimable_cpus"] = float(data["reclaimableCpus"])
    if data.get("reservedCpus") is not None:
        out["reserved_cpus"] = float(data["reservedCpus"])
    if data.get("scanListenerPortNonTls") is not None:
        out["scan_listener_port_non_tls"] = data["scanListenerPortNonTls"]
    if data.get("scanListenerPortTls") is not None:
        out["scan_listener_port_tls"] = data["scanListenerPortTls"]
    if data.get("shape") is not None:
        out["shape"] = data["shape"]
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    if data.get("timeDatabaseSslCertificateExpires") is not None:
        import datetime

        out["time_database_ssl_certificate_expires"] = datetime.datetime.fromisoformat(
            data["timeDatabaseSslCertificateExpires"].replace("Z", "+00:00")
        )
    if data.get("timeOrdsCertificateExpires") is not None:
        import datetime

        out["time_ords_certificate_expires"] = datetime.datetime.fromisoformat(
            data["timeOrdsCertificateExpires"].replace("Z", "+00:00")
        )
    if data.get("timeZone") is not None:
        out["time_zone"] = data["timeZone"]
    if data.get("totalContainerDatabases") is not None:
        out["total_container_databases"] = data["totalContainerDatabases"]
    if data.get("iamRoles") is not None:
        import capo_odb.types.iam_role_list

        out["iam_roles"] = capo_odb.types.iam_role_list._deserialize_aws_json_1_0(
            data["iamRoles"]
        )
    return out
