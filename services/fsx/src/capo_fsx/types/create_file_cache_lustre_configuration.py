"""Generated from Smithy shape ``com.amazonaws.fsx#CreateFileCacheLustreConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.file_cache_lustre_deployment_type
    import capo_fsx.types.file_cache_lustre_metadata_configuration
    import capo_fsx.types.per_unit_storage_throughput
    import capo_fsx.types.weekly_time


class CreateFileCacheLustreConfiguration(TypedDict, closed=True):
    per_unit_storage_throughput: NotRequired[
        "capo_fsx.types.per_unit_storage_throughput.PerUnitStorageThroughput"
    ]
    """<p>Provisions the amount of read and write throughput for each 1 tebibyte (TiB) of cache storage capacity, in MB/s/TiB. The only supported value is <code>1000</code>.</p>"""
    deployment_type: NotRequired[
        "capo_fsx.types.file_cache_lustre_deployment_type.FileCacheLustreDeploymentType"
    ]
    """<p>Specifies the cache deployment type, which must be <code>CACHE_1</code>.</p>"""
    weekly_maintenance_start_time: NotRequired["capo_fsx.types.weekly_time.WeeklyTime"]
    metadata_configuration: NotRequired[
        "capo_fsx.types.file_cache_lustre_metadata_configuration.FileCacheLustreMetadataConfiguration"
    ]
    """<p>The configuration for a Lustre MDT (Metadata Target) storage volume.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateFileCacheLustreConfiguration) -> dict:
    out: dict = {}
    if "per_unit_storage_throughput" in value:
        out["PerUnitStorageThroughput"] = value["per_unit_storage_throughput"]
    if "deployment_type" in value:
        import capo_fsx.types.file_cache_lustre_deployment_type

        out["DeploymentType"] = (
            capo_fsx.types.file_cache_lustre_deployment_type._serialize_aws_json_1_1(
                value["deployment_type"]
            )
        )
    if "weekly_maintenance_start_time" in value:
        out["WeeklyMaintenanceStartTime"] = value["weekly_maintenance_start_time"]
    if "metadata_configuration" in value:
        import capo_fsx.types.file_cache_lustre_metadata_configuration

        out["MetadataConfiguration"] = (
            capo_fsx.types.file_cache_lustre_metadata_configuration._serialize_aws_json_1_1(
                value["metadata_configuration"]
            )
        )
    return out
