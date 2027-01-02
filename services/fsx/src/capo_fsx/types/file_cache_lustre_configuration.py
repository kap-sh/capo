"""Generated from Smithy shape ``com.amazonaws.fsx#FileCacheLustreConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.file_cache_lustre_deployment_type
    import capo_fsx.types.file_cache_lustre_metadata_configuration
    import capo_fsx.types.lustre_file_system_mount_name
    import capo_fsx.types.lustre_log_configuration
    import capo_fsx.types.per_unit_storage_throughput
    import capo_fsx.types.weekly_time


class FileCacheLustreConfiguration(TypedDict, closed=True):
    per_unit_storage_throughput: NotRequired[
        "capo_fsx.types.per_unit_storage_throughput.PerUnitStorageThroughput"
    ]
    """<p>Per unit storage throughput represents the megabytes per second of read or write throughput per 1 tebibyte of storage provisioned. Cache throughput capacity is equal to Storage capacity (TiB) * PerUnitStorageThroughput (MB/s/TiB). The only supported value is <code>1000</code>.</p>"""
    deployment_type: NotRequired[
        "capo_fsx.types.file_cache_lustre_deployment_type.FileCacheLustreDeploymentType"
    ]
    """<p>The deployment type of the Amazon File Cache resource, which must be <code>CACHE_1</code>.</p>"""
    mount_name: NotRequired[
        "capo_fsx.types.lustre_file_system_mount_name.LustreFileSystemMountName"
    ]
    """<p>You use the <code>MountName</code> value when mounting the cache. If you pass a cache ID to the <code>DescribeFileCaches</code> operation, it returns the the <code>MountName</code> value as part of the cache's description.</p>"""
    weekly_maintenance_start_time: NotRequired["capo_fsx.types.weekly_time.WeeklyTime"]
    metadata_configuration: NotRequired[
        "capo_fsx.types.file_cache_lustre_metadata_configuration.FileCacheLustreMetadataConfiguration"
    ]
    """<p>The configuration for a Lustre MDT (Metadata Target) storage volume.</p>"""
    log_configuration: NotRequired[
        "capo_fsx.types.lustre_log_configuration.LustreLogConfiguration"
    ]
    """<p>The configuration for Lustre logging used to write the enabled logging events for your Amazon File Cache resource to Amazon CloudWatch Logs.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FileCacheLustreConfiguration:
    out: FileCacheLustreConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("PerUnitStorageThroughput") is not None:
        out["per_unit_storage_throughput"] = data["PerUnitStorageThroughput"]
    if data.get("DeploymentType") is not None:
        import capo_fsx.types.file_cache_lustre_deployment_type

        out["deployment_type"] = (
            capo_fsx.types.file_cache_lustre_deployment_type._deserialize_aws_json_1_1(
                data["DeploymentType"]
            )
        )
    if data.get("MountName") is not None:
        out["mount_name"] = data["MountName"]
    if data.get("WeeklyMaintenanceStartTime") is not None:
        out["weekly_maintenance_start_time"] = data["WeeklyMaintenanceStartTime"]
    if data.get("MetadataConfiguration") is not None:
        import capo_fsx.types.file_cache_lustre_metadata_configuration

        out["metadata_configuration"] = (
            capo_fsx.types.file_cache_lustre_metadata_configuration._deserialize_aws_json_1_1(
                data["MetadataConfiguration"]
            )
        )
    if data.get("LogConfiguration") is not None:
        import capo_fsx.types.lustre_log_configuration

        out["log_configuration"] = (
            capo_fsx.types.lustre_log_configuration._deserialize_aws_json_1_1(
                data["LogConfiguration"]
            )
        )
    return out
