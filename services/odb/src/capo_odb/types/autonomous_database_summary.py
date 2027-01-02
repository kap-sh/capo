"""Generated from Smithy shape ``com.amazonaws.odb#AutonomousDatabaseSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_odb.types.admin_password_source_summary
    import capo_odb.types.autonomous_database_apex
    import capo_odb.types.autonomous_database_connection_strings
    import capo_odb.types.autonomous_database_connection_urls
    import capo_odb.types.autonomous_database_resource_status
    import capo_odb.types.autonomous_maintenance_schedule_type
    import capo_odb.types.compute_model
    import capo_odb.types.customer_contacts
    import capo_odb.types.data_guard_role
    import capo_odb.types.data_safe_status
    import capo_odb.types.database_edition
    import capo_odb.types.database_management_status
    import capo_odb.types.database_standby_summary
    import capo_odb.types.database_tool_list
    import capo_odb.types.database_type
    import capo_odb.types.db_workload
    import capo_odb.types.disaster_recovery_configuration
    import capo_odb.types.disaster_recovery_type
    import capo_odb.types.encryption_summary
    import capo_odb.types.integer_list
    import capo_odb.types.license_model
    import capo_odb.types.long_term_backup_schedule
    import capo_odb.types.net_services_architecture
    import capo_odb.types.open_mode
    import capo_odb.types.operations_insights_status
    import capo_odb.types.permission_level
    import capo_odb.types.refreshable_mode
    import capo_odb.types.refreshable_status
    import capo_odb.types.resource_arn
    import capo_odb.types.resource_id
    import capo_odb.types.resource_id_or_arn
    import capo_odb.types.resource_pool_summary
    import capo_odb.types.scheduled_operation_details_list
    import capo_odb.types.standby_allowlisted_ips_source
    import capo_odb.types.string_list


class AutonomousDatabaseSummary(TypedDict, closed=True):
    autonomous_database_id: NotRequired[
        "capo_odb.types.resource_id_or_arn.ResourceIdOrArn"
    ]
    """<p>The unique identifier of the Autonomous Database.</p>"""
    autonomous_database_arn: NotRequired["capo_odb.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the Autonomous Database.</p>"""
    oci_resource_anchor_name: NotRequired["str"]
    """<p>The name of the Oracle Cloud Infrastructure (OCI) resource anchor associated with the Autonomous Database.</p>"""
    percent_progress: NotRequired["float"]
    """<p>The progress of the current operation on the Autonomous Database, as a percentage.</p>"""
    ocid: NotRequired["str"]
    """<p>The Oracle Cloud Identifier (OCID) of the Autonomous Database.</p>"""
    oci_url: NotRequired["str"]
    """<p>The URL for accessing the OCI console page for the Autonomous Database.</p>"""
    display_name: NotRequired["str"]
    """<p>The user-friendly name of the Autonomous Database.</p>"""
    db_name: NotRequired["str"]
    """<p>The name of the Autonomous Database.</p>"""
    source_id: NotRequired["str"]
    """<p>The unique identifier of the source from which the Autonomous Database was created.</p>"""
    status: NotRequired[
        "capo_odb.types.autonomous_database_resource_status.AutonomousDatabaseResourceStatus"
    ]
    """<p>The current status of the Autonomous Database.</p>"""
    status_reason: NotRequired["str"]
    """<p>Additional information about the current status of the Autonomous Database, if applicable.</p>"""
    database_type: NotRequired["capo_odb.types.database_type.DatabaseType"]
    """<p>The type of the Autonomous Database, either a regular database or a clone.</p>"""
    db_version: NotRequired["str"]
    """<p>The Oracle Database software version of the Autonomous Database.</p>"""
    db_workload: NotRequired["capo_odb.types.db_workload.DbWorkload"]
    """<p>The intended use of the Autonomous Database, such as transaction processing, data warehouse, JSON database, or APEX.</p>"""
    character_set: NotRequired["str"]
    """<p>The character set of the Autonomous Database.</p>"""
    ncharacter_set: NotRequired["str"]
    """<p>The national character set of the Autonomous Database.</p>"""
    database_edition: NotRequired["capo_odb.types.database_edition.DatabaseEdition"]
    """<p>The Oracle Database edition of the Autonomous Database.</p>"""
    license_model: NotRequired["capo_odb.types.license_model.LicenseModel"]
    """<p>The Oracle license model that applies to the Autonomous Database.</p>"""
    open_mode: NotRequired["capo_odb.types.open_mode.OpenMode"]
    """<p>The mode in which the Autonomous Database is open, either read-only or read/write.</p>"""
    permission_level: NotRequired["capo_odb.types.permission_level.PermissionLevel"]
    """<p>The permission level of the Autonomous Database.</p>"""
    is_mtls_connection_required: NotRequired["bool"]
    """<p>Indicates whether mutual TLS (mTLS) authentication is required to connect to the Autonomous Database.</p>"""
    autonomous_maintenance_schedule_type: NotRequired[
        "capo_odb.types.autonomous_maintenance_schedule_type.AutonomousMaintenanceScheduleType"
    ]
    """<p>The maintenance schedule type for the Autonomous Database.</p>"""
    net_services_architecture: NotRequired[
        "capo_odb.types.net_services_architecture.NetServicesArchitecture"
    ]
    """<p>The Oracle Net Services architecture of the Autonomous Database, either dedicated or shared.</p>"""
    available_upgrade_versions: NotRequired["capo_odb.types.string_list.StringList"]
    """<p>The list of Oracle Database software versions to which the Autonomous Database can be upgraded.</p>"""
    byol_compute_count_limit: NotRequired["int"]
    """<p>The maximum number of compute resources that you can allocate to the Autonomous Database under the bring-your-own-license (BYOL) model.</p>"""
    connection_string_details: NotRequired[
        "capo_odb.types.autonomous_database_connection_strings.AutonomousDatabaseConnectionStrings"
    ]
    """<p>The connection string details for the Autonomous Database.</p>"""
    service_console_url: NotRequired["str"]
    """<p>The URL for accessing the Oracle service console for the Autonomous Database.</p>"""
    sql_web_developer_url: NotRequired["str"]
    """<p>The URL for accessing Oracle SQL Developer Web for the Autonomous Database.</p>"""
    customer_contacts: NotRequired["capo_odb.types.customer_contacts.CustomerContacts"]
    """<p>The list of customer contacts that receive operational notifications from Oracle for the Autonomous Database.</p>"""
    apex_details: NotRequired[
        "capo_odb.types.autonomous_database_apex.AutonomousDatabaseApex"
    ]
    """<p>The Oracle Application Express (APEX) details for the Autonomous Database.</p>"""
    standby_db: NotRequired[
        "capo_odb.types.database_standby_summary.DatabaseStandbySummary"
    ]
    """<p>The details of the standby Autonomous Database in a cross-Region Oracle Data Guard configuration.</p>"""
    local_standby_db: NotRequired[
        "capo_odb.types.database_standby_summary.DatabaseStandbySummary"
    ]
    """<p>The details of the local standby Autonomous Database in an Oracle Data Guard configuration.</p>"""
    data_safe_status: NotRequired["capo_odb.types.data_safe_status.DataSafeStatus"]
    """<p>The status of the Oracle Data Safe registration for the Autonomous Database.</p>"""
    database_management_status: NotRequired[
        "capo_odb.types.database_management_status.DatabaseManagementStatus"
    ]
    """<p>The status of Oracle Database Management for the Autonomous Database.</p>"""
    operations_insights_status: NotRequired[
        "capo_odb.types.operations_insights_status.OperationsInsightsStatus"
    ]
    """<p>The status of Oracle Operations Insights for the Autonomous Database.</p>"""
    availability_zone: NotRequired["str"]
    """<p>The Availability Zone where the Autonomous Database is located.</p>"""
    availability_zone_id: NotRequired["str"]
    """<p>The unique identifier of the Availability Zone where the Autonomous Database is located.</p>"""
    maintenance_target_component: NotRequired["str"]
    """<p>The component on the Autonomous Database that the current maintenance is being applied to.</p>"""
    connection_urls: NotRequired[
        "capo_odb.types.autonomous_database_connection_urls.AutonomousDatabaseConnectionUrls"
    ]
    """<p>The connection URLs for accessing tools and services for the Autonomous Database.</p>"""
    db_tools_details: NotRequired["capo_odb.types.database_tool_list.DatabaseToolList"]
    """<p>The list of database management tools enabled for the Autonomous Database.</p>"""
    scheduled_operations: NotRequired[
        "capo_odb.types.scheduled_operation_details_list.ScheduledOperationDetailsList"
    ]
    """<p>The list of scheduled start and stop times for the Autonomous Database.</p>"""
    resource_pool_leader_id: NotRequired["str"]
    """<p>The unique identifier of the resource pool leader Autonomous Database.</p>"""
    compute_count: NotRequired["float"]
    """<p>The compute capacity, in number of Elastic CPUs (ECPUs) or Oracle CPUs (OCPUs), assigned to the Autonomous Database.</p>"""
    compute_model: NotRequired["capo_odb.types.compute_model.ComputeModel"]
    """<p>The compute model of the Autonomous Database, either ECPU or OCPU.</p>"""
    cpu_core_count: NotRequired["int"]
    """<p>The number of CPU cores allocated to the Autonomous Database.</p>"""
    memory_per_oracle_compute_unit_in_g_bs: NotRequired["int"]
    """<p>The amount of memory allocated per Oracle Compute Unit, in GB.</p>"""
    provisionable_cpus: NotRequired["capo_odb.types.integer_list.IntegerList"]
    """<p>The list of CPU core counts that you can provision for the Autonomous Database.</p>"""
    is_auto_scaling_enabled: NotRequired["bool"]
    """<p>Indicates whether automatic scaling of the compute resources is enabled for the Autonomous Database.</p>"""
    data_storage_size_in_t_bs: NotRequired["float"]
    """<p>The size, in terabytes (TB), of the data volume allocated for the Autonomous Database.</p>"""
    data_storage_size_in_g_bs: NotRequired["int"]
    """<p>The size, in gigabytes (GB), of the data volume allocated for the Autonomous Database.</p>"""
    used_data_storage_size_in_t_bs: NotRequired["float"]
    """<p>The amount of data storage currently in use by the Autonomous Database, in TB.</p>"""
    used_data_storage_size_in_g_bs: NotRequired["int"]
    """<p>The amount of data storage currently in use by the Autonomous Database, in GB.</p>"""
    actual_used_data_storage_size_in_t_bs: NotRequired["float"]
    """<p>The actual amount of data storage currently in use by the Autonomous Database, in TB.</p>"""
    allocated_storage_size_in_t_bs: NotRequired["float"]
    """<p>The amount of storage currently allocated to the Autonomous Database, in TB.</p>"""
    in_memory_area_in_g_bs: NotRequired["int"]
    """<p>The size of the in-memory area of the Autonomous Database, in GB.</p>"""
    is_auto_scaling_for_storage_enabled: NotRequired["bool"]
    """<p>Indicates whether automatic scaling of the storage is enabled for the Autonomous Database.</p>"""
    odb_network_id: NotRequired["capo_odb.types.resource_id.ResourceId"]
    """<p>The unique identifier of the ODB network associated with the Autonomous Database.</p>"""
    odb_network_arn: NotRequired["capo_odb.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the ODB network associated with the Autonomous Database.</p>"""
    private_endpoint: NotRequired["str"]
    """<p>The private endpoint for the Autonomous Database.</p>"""
    private_endpoint_ip: NotRequired["str"]
    """<p>The private endpoint IP address for the Autonomous Database.</p>"""
    private_endpoint_label: NotRequired["str"]
    """<p>The private endpoint label for the Autonomous Database.</p>"""
    allowlisted_ips: NotRequired["capo_odb.types.string_list.StringList"]
    """<p>The list of IP addresses that are allowed to access the Autonomous Database.</p>"""
    standby_allowlisted_ips: NotRequired["capo_odb.types.string_list.StringList"]
    """<p>The list of IP addresses that are allowed to access the standby Autonomous Database.</p>"""
    standby_allowlisted_ips_source: NotRequired[
        "capo_odb.types.standby_allowlisted_ips_source.StandbyAllowlistedIpsSource"
    ]
    """<p>The source of the allowlisted IP addresses for the standby Autonomous Database.</p>"""
    is_local_data_guard_enabled: NotRequired["bool"]
    """<p>Indicates whether local Oracle Data Guard is enabled for the Autonomous Database.</p>"""
    is_remote_data_guard_enabled: NotRequired["bool"]
    """<p>Indicates whether remote Oracle Data Guard is enabled for the Autonomous Database.</p>"""
    local_disaster_recovery_type: NotRequired[
        "capo_odb.types.disaster_recovery_type.DisasterRecoveryType"
    ]
    """<p>The type of local disaster recovery configured for the Autonomous Database.</p>"""
    role: NotRequired["capo_odb.types.data_guard_role.DataGuardRole"]
    """<p>The Oracle Data Guard role of the Autonomous Database.</p>"""
    peer_db_ids: NotRequired["capo_odb.types.string_list.StringList"]
    """<p>The list of unique identifiers of the peer Autonomous Databases.</p>"""
    failed_data_recovery_in_seconds: NotRequired["int"]
    """<p>The amount of time, in seconds, that the data in the Autonomous Database is behind the data in the primary database.</p>"""
    local_adg_auto_failover_max_data_loss_limit: NotRequired["int"]
    """<p>The maximum data loss limit, in seconds, for automatic failover to the local Oracle Data Guard standby database.</p>"""
    remote_disaster_recovery_configuration: NotRequired[
        "capo_odb.types.disaster_recovery_configuration.DisasterRecoveryConfiguration"
    ]
    """<p>The configuration of the remote disaster recovery for the Autonomous Database.</p>"""
    is_refreshable_clone: NotRequired["bool"]
    """<p>Indicates whether the Autonomous Database is a refreshable clone.</p>"""
    refreshable_mode: NotRequired["capo_odb.types.refreshable_mode.RefreshableMode"]
    """<p>The refresh mode of the refreshable clone Autonomous Database.</p>"""
    refreshable_status: NotRequired[
        "capo_odb.types.refreshable_status.RefreshableStatus"
    ]
    """<p>The refresh status of the refreshable clone Autonomous Database.</p>"""
    auto_refresh_frequency_in_seconds: NotRequired["int"]
    """<p>The frequency, in seconds, at which the refreshable clone Autonomous Database is automatically refreshed.</p>"""
    auto_refresh_point_lag_in_seconds: NotRequired["int"]
    """<p>The time lag, in seconds, between the refreshable clone and its source Autonomous Database.</p>"""
    is_reconnect_clone_enabled: NotRequired["bool"]
    """<p>Indicates whether reconnecting the refreshable clone to its source Autonomous Database is enabled.</p>"""
    clone_table_space_list: NotRequired["capo_odb.types.integer_list.IntegerList"]
    """<p>The list of tablespace identifiers to clone for the Autonomous Database.</p>"""
    backup_retention_period_in_days: NotRequired["int"]
    """<p>The retention period, in days, for automatic backups of the Autonomous Database.</p>"""
    long_term_backup_schedule: NotRequired[
        "capo_odb.types.long_term_backup_schedule.LongTermBackupSchedule"
    ]
    """<p>The long-term backup schedule for the Autonomous Database.</p>"""
    is_backup_retention_locked: NotRequired["bool"]
    """<p>Indicates whether the backup retention period of the Autonomous Database is locked.</p>"""
    total_backup_storage_size_in_g_bs: NotRequired["float"]
    """<p>The total amount of backup storage used by the Autonomous Database, in GB.</p>"""
    resource_pool_summary: NotRequired[
        "capo_odb.types.resource_pool_summary.ResourcePoolSummary"
    ]
    """<p>The configuration of the resource pool for the Autonomous Database.</p>"""
    encryption_summary: NotRequired[
        "capo_odb.types.encryption_summary.EncryptionSummary"
    ]
    """<p>The encryption configuration for the Autonomous Database.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the Autonomous Database was created.</p>"""
    time_of_last_backup: NotRequired["datetime.datetime"]
    """<p>The date and time of the last backup of the Autonomous Database.</p>"""
    time_maintenance_begin: NotRequired["datetime.datetime"]
    """<p>The date and time when the next maintenance of the Autonomous Database begins.</p>"""
    time_maintenance_end: NotRequired["datetime.datetime"]
    """<p>The date and time when the next maintenance of the Autonomous Database ends.</p>"""
    time_local_data_guard_enabled: NotRequired["datetime.datetime"]
    """<p>The date and time when local Oracle Data Guard was enabled for the Autonomous Database.</p>"""
    time_data_guard_role_changed: NotRequired["datetime.datetime"]
    """<p>The date and time when the Oracle Data Guard role of the Autonomous Database last changed.</p>"""
    time_of_last_switchover: NotRequired["datetime.datetime"]
    """<p>The date and time of the last switchover operation for the Autonomous Database.</p>"""
    time_of_last_failover: NotRequired["datetime.datetime"]
    """<p>The date and time of the last failover operation for the Autonomous Database.</p>"""
    time_of_last_refresh: NotRequired["datetime.datetime"]
    """<p>The date and time of the last refresh of the refreshable clone Autonomous Database.</p>"""
    time_of_last_refresh_point: NotRequired["datetime.datetime"]
    """<p>The date and time as of which the data in the refreshable clone Autonomous Database is current.</p>"""
    time_of_next_refresh: NotRequired["datetime.datetime"]
    """<p>The date and time of the next scheduled refresh of the refreshable clone Autonomous Database.</p>"""
    time_of_auto_refresh_start: NotRequired["datetime.datetime"]
    """<p>The date and time at which the automatic refresh of the refreshable clone Autonomous Database starts.</p>"""
    time_deletion_of_free_autonomous_database: NotRequired["datetime.datetime"]
    """<p>The date and time when the inactive Always Free Autonomous Database is scheduled to be automatically deleted.</p>"""
    time_reclamation_of_free_autonomous_database: NotRequired["datetime.datetime"]
    """<p>The date and time when the Always Free Autonomous Database is scheduled to be stopped because of inactivity.</p>"""
    time_disaster_recovery_role_changed: NotRequired["datetime.datetime"]
    """<p>The date and time when the disaster recovery role of the Autonomous Database last changed.</p>"""
    time_until_reconnect_clone_enabled: NotRequired["datetime.datetime"]
    """<p>The date and time until which reconnecting the refreshable clone to its source Autonomous Database is allowed.</p>"""
    next_long_term_backup_time_stamp: NotRequired["datetime.datetime"]
    """<p>The date and time of the next scheduled long-term backup of the Autonomous Database.</p>"""
    time_undeleted: NotRequired["datetime.datetime"]
    """<p>The date and time when the Autonomous Database was restored after deletion.</p>"""
    admin_password_source_summary: NotRequired[
        "capo_odb.types.admin_password_source_summary.AdminPasswordSourceSummary"
    ]
    """<p>The summary of the admin password source configuration for the Autonomous Database.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AutonomousDatabaseSummary:
    out: AutonomousDatabaseSummary = {}  # type: ignore[typeddict-item]
    if data.get("autonomousDatabaseId") is not None:
        out["autonomous_database_id"] = data["autonomousDatabaseId"]
    if data.get("autonomousDatabaseArn") is not None:
        out["autonomous_database_arn"] = data["autonomousDatabaseArn"]
    if data.get("ociResourceAnchorName") is not None:
        out["oci_resource_anchor_name"] = data["ociResourceAnchorName"]
    if data.get("percentProgress") is not None:
        out["percent_progress"] = float(data["percentProgress"])
    if data.get("ocid") is not None:
        out["ocid"] = data["ocid"]
    if data.get("ociUrl") is not None:
        out["oci_url"] = data["ociUrl"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("dbName") is not None:
        out["db_name"] = data["dbName"]
    if data.get("sourceId") is not None:
        out["source_id"] = data["sourceId"]
    if data.get("status") is not None:
        import capo_odb.types.autonomous_database_resource_status

        out["status"] = (
            capo_odb.types.autonomous_database_resource_status._deserialize_aws_json_1_0(
                data["status"]
            )
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("databaseType") is not None:
        import capo_odb.types.database_type

        out["database_type"] = capo_odb.types.database_type._deserialize_aws_json_1_0(
            data["databaseType"]
        )
    if data.get("dbVersion") is not None:
        out["db_version"] = data["dbVersion"]
    if data.get("dbWorkload") is not None:
        import capo_odb.types.db_workload

        out["db_workload"] = capo_odb.types.db_workload._deserialize_aws_json_1_0(
            data["dbWorkload"]
        )
    if data.get("characterSet") is not None:
        out["character_set"] = data["characterSet"]
    if data.get("ncharacterSet") is not None:
        out["ncharacter_set"] = data["ncharacterSet"]
    if data.get("databaseEdition") is not None:
        import capo_odb.types.database_edition

        out["database_edition"] = (
            capo_odb.types.database_edition._deserialize_aws_json_1_0(
                data["databaseEdition"]
            )
        )
    if data.get("licenseModel") is not None:
        import capo_odb.types.license_model

        out["license_model"] = capo_odb.types.license_model._deserialize_aws_json_1_0(
            data["licenseModel"]
        )
    if data.get("openMode") is not None:
        import capo_odb.types.open_mode

        out["open_mode"] = capo_odb.types.open_mode._deserialize_aws_json_1_0(
            data["openMode"]
        )
    if data.get("permissionLevel") is not None:
        import capo_odb.types.permission_level

        out["permission_level"] = (
            capo_odb.types.permission_level._deserialize_aws_json_1_0(
                data["permissionLevel"]
            )
        )
    if data.get("isMtlsConnectionRequired") is not None:
        out["is_mtls_connection_required"] = data["isMtlsConnectionRequired"]
    if data.get("autonomousMaintenanceScheduleType") is not None:
        import capo_odb.types.autonomous_maintenance_schedule_type

        out["autonomous_maintenance_schedule_type"] = (
            capo_odb.types.autonomous_maintenance_schedule_type._deserialize_aws_json_1_0(
                data["autonomousMaintenanceScheduleType"]
            )
        )
    if data.get("netServicesArchitecture") is not None:
        import capo_odb.types.net_services_architecture

        out["net_services_architecture"] = (
            capo_odb.types.net_services_architecture._deserialize_aws_json_1_0(
                data["netServicesArchitecture"]
            )
        )
    if data.get("availableUpgradeVersions") is not None:
        import capo_odb.types.string_list

        out["available_upgrade_versions"] = (
            capo_odb.types.string_list._deserialize_aws_json_1_0(
                data["availableUpgradeVersions"]
            )
        )
    if data.get("byolComputeCountLimit") is not None:
        out["byol_compute_count_limit"] = data["byolComputeCountLimit"]
    if data.get("connectionStringDetails") is not None:
        import capo_odb.types.autonomous_database_connection_strings

        out["connection_string_details"] = (
            capo_odb.types.autonomous_database_connection_strings._deserialize_aws_json_1_0(
                data["connectionStringDetails"]
            )
        )
    if data.get("serviceConsoleUrl") is not None:
        out["service_console_url"] = data["serviceConsoleUrl"]
    if data.get("sqlWebDeveloperUrl") is not None:
        out["sql_web_developer_url"] = data["sqlWebDeveloperUrl"]
    if data.get("customerContacts") is not None:
        import capo_odb.types.customer_contacts

        out["customer_contacts"] = (
            capo_odb.types.customer_contacts._deserialize_aws_json_1_0(
                data["customerContacts"]
            )
        )
    if data.get("apexDetails") is not None:
        import capo_odb.types.autonomous_database_apex

        out["apex_details"] = (
            capo_odb.types.autonomous_database_apex._deserialize_aws_json_1_0(
                data["apexDetails"]
            )
        )
    if data.get("standbyDb") is not None:
        import capo_odb.types.database_standby_summary

        out["standby_db"] = (
            capo_odb.types.database_standby_summary._deserialize_aws_json_1_0(
                data["standbyDb"]
            )
        )
    if data.get("localStandbyDb") is not None:
        import capo_odb.types.database_standby_summary

        out["local_standby_db"] = (
            capo_odb.types.database_standby_summary._deserialize_aws_json_1_0(
                data["localStandbyDb"]
            )
        )
    if data.get("dataSafeStatus") is not None:
        import capo_odb.types.data_safe_status

        out["data_safe_status"] = (
            capo_odb.types.data_safe_status._deserialize_aws_json_1_0(
                data["dataSafeStatus"]
            )
        )
    if data.get("databaseManagementStatus") is not None:
        import capo_odb.types.database_management_status

        out["database_management_status"] = (
            capo_odb.types.database_management_status._deserialize_aws_json_1_0(
                data["databaseManagementStatus"]
            )
        )
    if data.get("operationsInsightsStatus") is not None:
        import capo_odb.types.operations_insights_status

        out["operations_insights_status"] = (
            capo_odb.types.operations_insights_status._deserialize_aws_json_1_0(
                data["operationsInsightsStatus"]
            )
        )
    if data.get("availabilityZone") is not None:
        out["availability_zone"] = data["availabilityZone"]
    if data.get("availabilityZoneId") is not None:
        out["availability_zone_id"] = data["availabilityZoneId"]
    if data.get("maintenanceTargetComponent") is not None:
        out["maintenance_target_component"] = data["maintenanceTargetComponent"]
    if data.get("connectionUrls") is not None:
        import capo_odb.types.autonomous_database_connection_urls

        out["connection_urls"] = (
            capo_odb.types.autonomous_database_connection_urls._deserialize_aws_json_1_0(
                data["connectionUrls"]
            )
        )
    if data.get("dbToolsDetails") is not None:
        import capo_odb.types.database_tool_list

        out["db_tools_details"] = (
            capo_odb.types.database_tool_list._deserialize_aws_json_1_0(
                data["dbToolsDetails"]
            )
        )
    if data.get("scheduledOperations") is not None:
        import capo_odb.types.scheduled_operation_details_list

        out["scheduled_operations"] = (
            capo_odb.types.scheduled_operation_details_list._deserialize_aws_json_1_0(
                data["scheduledOperations"]
            )
        )
    if data.get("resourcePoolLeaderId") is not None:
        out["resource_pool_leader_id"] = data["resourcePoolLeaderId"]
    if data.get("computeCount") is not None:
        out["compute_count"] = float(data["computeCount"])
    if data.get("computeModel") is not None:
        import capo_odb.types.compute_model

        out["compute_model"] = capo_odb.types.compute_model._deserialize_aws_json_1_0(
            data["computeModel"]
        )
    if data.get("cpuCoreCount") is not None:
        out["cpu_core_count"] = data["cpuCoreCount"]
    if data.get("memoryPerOracleComputeUnitInGBs") is not None:
        out["memory_per_oracle_compute_unit_in_g_bs"] = data[
            "memoryPerOracleComputeUnitInGBs"
        ]
    if data.get("provisionableCpus") is not None:
        import capo_odb.types.integer_list

        out["provisionable_cpus"] = (
            capo_odb.types.integer_list._deserialize_aws_json_1_0(
                data["provisionableCpus"]
            )
        )
    if data.get("isAutoScalingEnabled") is not None:
        out["is_auto_scaling_enabled"] = data["isAutoScalingEnabled"]
    if data.get("dataStorageSizeInTBs") is not None:
        out["data_storage_size_in_t_bs"] = float(data["dataStorageSizeInTBs"])
    if data.get("dataStorageSizeInGBs") is not None:
        out["data_storage_size_in_g_bs"] = data["dataStorageSizeInGBs"]
    if data.get("usedDataStorageSizeInTBs") is not None:
        out["used_data_storage_size_in_t_bs"] = float(data["usedDataStorageSizeInTBs"])
    if data.get("usedDataStorageSizeInGBs") is not None:
        out["used_data_storage_size_in_g_bs"] = data["usedDataStorageSizeInGBs"]
    if data.get("actualUsedDataStorageSizeInTBs") is not None:
        out["actual_used_data_storage_size_in_t_bs"] = float(
            data["actualUsedDataStorageSizeInTBs"]
        )
    if data.get("allocatedStorageSizeInTBs") is not None:
        out["allocated_storage_size_in_t_bs"] = float(data["allocatedStorageSizeInTBs"])
    if data.get("inMemoryAreaInGBs") is not None:
        out["in_memory_area_in_g_bs"] = data["inMemoryAreaInGBs"]
    if data.get("isAutoScalingForStorageEnabled") is not None:
        out["is_auto_scaling_for_storage_enabled"] = data[
            "isAutoScalingForStorageEnabled"
        ]
    if data.get("odbNetworkId") is not None:
        out["odb_network_id"] = data["odbNetworkId"]
    if data.get("odbNetworkArn") is not None:
        out["odb_network_arn"] = data["odbNetworkArn"]
    if data.get("privateEndpoint") is not None:
        out["private_endpoint"] = data["privateEndpoint"]
    if data.get("privateEndpointIp") is not None:
        out["private_endpoint_ip"] = data["privateEndpointIp"]
    if data.get("privateEndpointLabel") is not None:
        out["private_endpoint_label"] = data["privateEndpointLabel"]
    if data.get("allowlistedIps") is not None:
        import capo_odb.types.string_list

        out["allowlisted_ips"] = capo_odb.types.string_list._deserialize_aws_json_1_0(
            data["allowlistedIps"]
        )
    if data.get("standbyAllowlistedIps") is not None:
        import capo_odb.types.string_list

        out["standby_allowlisted_ips"] = (
            capo_odb.types.string_list._deserialize_aws_json_1_0(
                data["standbyAllowlistedIps"]
            )
        )
    if data.get("standbyAllowlistedIpsSource") is not None:
        import capo_odb.types.standby_allowlisted_ips_source

        out["standby_allowlisted_ips_source"] = (
            capo_odb.types.standby_allowlisted_ips_source._deserialize_aws_json_1_0(
                data["standbyAllowlistedIpsSource"]
            )
        )
    if data.get("isLocalDataGuardEnabled") is not None:
        out["is_local_data_guard_enabled"] = data["isLocalDataGuardEnabled"]
    if data.get("isRemoteDataGuardEnabled") is not None:
        out["is_remote_data_guard_enabled"] = data["isRemoteDataGuardEnabled"]
    if data.get("localDisasterRecoveryType") is not None:
        import capo_odb.types.disaster_recovery_type

        out["local_disaster_recovery_type"] = (
            capo_odb.types.disaster_recovery_type._deserialize_aws_json_1_0(
                data["localDisasterRecoveryType"]
            )
        )
    if data.get("role") is not None:
        import capo_odb.types.data_guard_role

        out["role"] = capo_odb.types.data_guard_role._deserialize_aws_json_1_0(
            data["role"]
        )
    if data.get("peerDbIds") is not None:
        import capo_odb.types.string_list

        out["peer_db_ids"] = capo_odb.types.string_list._deserialize_aws_json_1_0(
            data["peerDbIds"]
        )
    if data.get("failedDataRecoveryInSeconds") is not None:
        out["failed_data_recovery_in_seconds"] = data["failedDataRecoveryInSeconds"]
    if data.get("localAdgAutoFailoverMaxDataLossLimit") is not None:
        out["local_adg_auto_failover_max_data_loss_limit"] = data[
            "localAdgAutoFailoverMaxDataLossLimit"
        ]
    if data.get("remoteDisasterRecoveryConfiguration") is not None:
        import capo_odb.types.disaster_recovery_configuration

        out["remote_disaster_recovery_configuration"] = (
            capo_odb.types.disaster_recovery_configuration._deserialize_aws_json_1_0(
                data["remoteDisasterRecoveryConfiguration"]
            )
        )
    if data.get("isRefreshableClone") is not None:
        out["is_refreshable_clone"] = data["isRefreshableClone"]
    if data.get("refreshableMode") is not None:
        import capo_odb.types.refreshable_mode

        out["refreshable_mode"] = (
            capo_odb.types.refreshable_mode._deserialize_aws_json_1_0(
                data["refreshableMode"]
            )
        )
    if data.get("refreshableStatus") is not None:
        import capo_odb.types.refreshable_status

        out["refreshable_status"] = (
            capo_odb.types.refreshable_status._deserialize_aws_json_1_0(
                data["refreshableStatus"]
            )
        )
    if data.get("autoRefreshFrequencyInSeconds") is not None:
        out["auto_refresh_frequency_in_seconds"] = data["autoRefreshFrequencyInSeconds"]
    if data.get("autoRefreshPointLagInSeconds") is not None:
        out["auto_refresh_point_lag_in_seconds"] = data["autoRefreshPointLagInSeconds"]
    if data.get("isReconnectCloneEnabled") is not None:
        out["is_reconnect_clone_enabled"] = data["isReconnectCloneEnabled"]
    if data.get("cloneTableSpaceList") is not None:
        import capo_odb.types.integer_list

        out["clone_table_space_list"] = (
            capo_odb.types.integer_list._deserialize_aws_json_1_0(
                data["cloneTableSpaceList"]
            )
        )
    if data.get("backupRetentionPeriodInDays") is not None:
        out["backup_retention_period_in_days"] = data["backupRetentionPeriodInDays"]
    if data.get("longTermBackupSchedule") is not None:
        import capo_odb.types.long_term_backup_schedule

        out["long_term_backup_schedule"] = (
            capo_odb.types.long_term_backup_schedule._deserialize_aws_json_1_0(
                data["longTermBackupSchedule"]
            )
        )
    if data.get("isBackupRetentionLocked") is not None:
        out["is_backup_retention_locked"] = data["isBackupRetentionLocked"]
    if data.get("totalBackupStorageSizeInGBs") is not None:
        out["total_backup_storage_size_in_g_bs"] = float(
            data["totalBackupStorageSizeInGBs"]
        )
    if data.get("resourcePoolSummary") is not None:
        import capo_odb.types.resource_pool_summary

        out["resource_pool_summary"] = (
            capo_odb.types.resource_pool_summary._deserialize_aws_json_1_0(
                data["resourcePoolSummary"]
            )
        )
    if data.get("encryptionSummary") is not None:
        import capo_odb.types.encryption_summary

        out["encryption_summary"] = (
            capo_odb.types.encryption_summary._deserialize_aws_json_1_0(
                data["encryptionSummary"]
            )
        )
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    if data.get("timeOfLastBackup") is not None:
        import datetime

        out["time_of_last_backup"] = datetime.datetime.fromisoformat(
            data["timeOfLastBackup"].replace("Z", "+00:00")
        )
    if data.get("timeMaintenanceBegin") is not None:
        import datetime

        out["time_maintenance_begin"] = datetime.datetime.fromisoformat(
            data["timeMaintenanceBegin"].replace("Z", "+00:00")
        )
    if data.get("timeMaintenanceEnd") is not None:
        import datetime

        out["time_maintenance_end"] = datetime.datetime.fromisoformat(
            data["timeMaintenanceEnd"].replace("Z", "+00:00")
        )
    if data.get("timeLocalDataGuardEnabled") is not None:
        import datetime

        out["time_local_data_guard_enabled"] = datetime.datetime.fromisoformat(
            data["timeLocalDataGuardEnabled"].replace("Z", "+00:00")
        )
    if data.get("timeDataGuardRoleChanged") is not None:
        import datetime

        out["time_data_guard_role_changed"] = datetime.datetime.fromisoformat(
            data["timeDataGuardRoleChanged"].replace("Z", "+00:00")
        )
    if data.get("timeOfLastSwitchover") is not None:
        import datetime

        out["time_of_last_switchover"] = datetime.datetime.fromisoformat(
            data["timeOfLastSwitchover"].replace("Z", "+00:00")
        )
    if data.get("timeOfLastFailover") is not None:
        import datetime

        out["time_of_last_failover"] = datetime.datetime.fromisoformat(
            data["timeOfLastFailover"].replace("Z", "+00:00")
        )
    if data.get("timeOfLastRefresh") is not None:
        import datetime

        out["time_of_last_refresh"] = datetime.datetime.fromisoformat(
            data["timeOfLastRefresh"].replace("Z", "+00:00")
        )
    if data.get("timeOfLastRefreshPoint") is not None:
        import datetime

        out["time_of_last_refresh_point"] = datetime.datetime.fromisoformat(
            data["timeOfLastRefreshPoint"].replace("Z", "+00:00")
        )
    if data.get("timeOfNextRefresh") is not None:
        import datetime

        out["time_of_next_refresh"] = datetime.datetime.fromisoformat(
            data["timeOfNextRefresh"].replace("Z", "+00:00")
        )
    if data.get("timeOfAutoRefreshStart") is not None:
        import datetime

        out["time_of_auto_refresh_start"] = datetime.datetime.fromisoformat(
            data["timeOfAutoRefreshStart"].replace("Z", "+00:00")
        )
    if data.get("timeDeletionOfFreeAutonomousDatabase") is not None:
        import datetime

        out["time_deletion_of_free_autonomous_database"] = (
            datetime.datetime.fromisoformat(
                data["timeDeletionOfFreeAutonomousDatabase"].replace("Z", "+00:00")
            )
        )
    if data.get("timeReclamationOfFreeAutonomousDatabase") is not None:
        import datetime

        out["time_reclamation_of_free_autonomous_database"] = (
            datetime.datetime.fromisoformat(
                data["timeReclamationOfFreeAutonomousDatabase"].replace("Z", "+00:00")
            )
        )
    if data.get("timeDisasterRecoveryRoleChanged") is not None:
        import datetime

        out["time_disaster_recovery_role_changed"] = datetime.datetime.fromisoformat(
            data["timeDisasterRecoveryRoleChanged"].replace("Z", "+00:00")
        )
    if data.get("timeUntilReconnectCloneEnabled") is not None:
        import datetime

        out["time_until_reconnect_clone_enabled"] = datetime.datetime.fromisoformat(
            data["timeUntilReconnectCloneEnabled"].replace("Z", "+00:00")
        )
    if data.get("nextLongTermBackupTimeStamp") is not None:
        import datetime

        out["next_long_term_backup_time_stamp"] = datetime.datetime.fromisoformat(
            data["nextLongTermBackupTimeStamp"].replace("Z", "+00:00")
        )
    if data.get("timeUndeleted") is not None:
        import datetime

        out["time_undeleted"] = datetime.datetime.fromisoformat(
            data["timeUndeleted"].replace("Z", "+00:00")
        )
    if data.get("adminPasswordSourceSummary") is not None:
        import capo_odb.types.admin_password_source_summary

        out["admin_password_source_summary"] = (
            capo_odb.types.admin_password_source_summary._deserialize_aws_json_1_0(
                data["adminPasswordSourceSummary"]
            )
        )
    return out


def _redact_sensitive(value: AutonomousDatabaseSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "customer_contacts" in value:
        import capo_odb.types.customer_contacts

        out["customer_contacts"] = capo_odb.types.customer_contacts._redact_sensitive(
            value["customer_contacts"]
        )
    return out
