"""Generated from Smithy shape ``com.amazonaws.fsx#OpenZFSFileSystemConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.automatic_backup_retention_days
    import capo_fsx.types.daily_time
    import capo_fsx.types.disk_iops_configuration
    import capo_fsx.types.flag
    import capo_fsx.types.ip_address
    import capo_fsx.types.ip_address_range
    import capo_fsx.types.ipv6_address_range
    import capo_fsx.types.megabytes_per_second
    import capo_fsx.types.open_zfs_deployment_type
    import capo_fsx.types.open_zfs_read_cache_configuration
    import capo_fsx.types.route_table_ids
    import capo_fsx.types.subnet_id
    import capo_fsx.types.volume_id
    import capo_fsx.types.weekly_time


class OpenZFSFileSystemConfiguration(TypedDict, closed=True):
    automatic_backup_retention_days: NotRequired[
        "capo_fsx.types.automatic_backup_retention_days.AutomaticBackupRetentionDays"
    ]
    copy_tags_to_backups: NotRequired["capo_fsx.types.flag.Flag"]
    """<p>A Boolean value indicating whether tags on the file system should be copied to backups. If it's set to <code>true</code>, all tags on the file system are copied to all automatic backups and any user-initiated backups where the user doesn't specify any tags. If this value is <code>true</code> and you specify one or more tags, only the specified tags are copied to backups. If you specify one or more tags when creating a user-initiated backup, no tags are copied from the file system, regardless of this value. </p>"""
    copy_tags_to_volumes: NotRequired["capo_fsx.types.flag.Flag"]
    """<p>A Boolean value indicating whether tags for the volume should be copied to snapshots. This value defaults to <code>false</code>. If it's set to <code>true</code>, all tags for the volume are copied to snapshots where the user doesn't specify tags. If this value is <code>true</code> and you specify one or more tags, only the specified tags are copied to snapshots. If you specify one or more tags when creating the snapshot, no tags are copied from the volume, regardless of this value. </p>"""
    daily_automatic_backup_start_time: NotRequired[
        "capo_fsx.types.daily_time.DailyTime"
    ]
    deployment_type: NotRequired[
        "capo_fsx.types.open_zfs_deployment_type.OpenZFSDeploymentType"
    ]
    """<p>Specifies the file-system deployment type. Amazon FSx for OpenZFS supports <code>MULTI_AZ_1</code>, <code>SINGLE_AZ_HA_2</code>, <code>SINGLE_AZ_HA_1</code>, <code>SINGLE_AZ_2</code>, and <code>SINGLE_AZ_1</code>.</p>"""
    throughput_capacity: NotRequired[
        "capo_fsx.types.megabytes_per_second.MegabytesPerSecond"
    ]
    """<p>The throughput of an Amazon FSx file system, measured in megabytes per second (MBps).</p>"""
    weekly_maintenance_start_time: NotRequired["capo_fsx.types.weekly_time.WeeklyTime"]
    disk_iops_configuration: NotRequired[
        "capo_fsx.types.disk_iops_configuration.DiskIopsConfiguration"
    ]
    root_volume_id: NotRequired["capo_fsx.types.volume_id.VolumeId"]
    """<p>The ID of the root volume of the OpenZFS file system. </p>"""
    preferred_subnet_id: NotRequired["capo_fsx.types.subnet_id.SubnetId"]
    """<p>Required when <code>DeploymentType</code> is set to <code>MULTI_AZ_1</code>. This specifies the subnet in which you want the preferred file server to be located.</p>"""
    endpoint_ip_address_range: NotRequired[
        "capo_fsx.types.ip_address_range.IpAddressRange"
    ]
    """<p>(Multi-AZ only) Specifies the IPv4 address range in which the endpoints to access your file system will be created. By default in the Amazon FSx API and Amazon FSx console, Amazon FSx selects an available /28 IP address range for you from one of the VPC's CIDR ranges. You can have overlapping endpoint IP addresses for file systems deployed in the same VPC/route tables.</p>"""
    endpoint_ipv6_address_range: NotRequired[
        "capo_fsx.types.ipv6_address_range.Ipv6AddressRange"
    ]
    """<p>(Multi-AZ only) Specifies the IPv6 address range in which the endpoints to access your file system will be created. By default in the Amazon FSx API and Amazon FSx console, Amazon FSx selects an available /118 IP address range for you from one of the VPC's CIDR ranges. You can have overlapping endpoint IP addresses for file systems deployed in the same VPC/route tables, as long as they don't overlap with any subnet.</p>"""
    route_table_ids: NotRequired["capo_fsx.types.route_table_ids.RouteTableIds"]
    """<p>(Multi-AZ only) The VPC route tables in which your file system's endpoints are created.</p>"""
    endpoint_ip_address: NotRequired["capo_fsx.types.ip_address.IpAddress"]
    """<p>The IPv4 address of the endpoint that is used to access data or to manage the file system.</p>"""
    endpoint_ipv6_address: NotRequired["capo_fsx.types.ip_address.IpAddress"]
    """<p>The IPv6 address of the endpoint that is used to access data or to manage the file system.</p>"""
    read_cache_configuration: NotRequired[
        "capo_fsx.types.open_zfs_read_cache_configuration.OpenZFSReadCacheConfiguration"
    ]
    """<p> Required when <code>StorageType</code> is set to <code>INTELLIGENT_TIERING</code>. Specifies the optional provisioned SSD read cache. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OpenZFSFileSystemConfiguration:
    out: OpenZFSFileSystemConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("AutomaticBackupRetentionDays") is not None:
        out["automatic_backup_retention_days"] = data["AutomaticBackupRetentionDays"]
    if data.get("CopyTagsToBackups") is not None:
        out["copy_tags_to_backups"] = data["CopyTagsToBackups"]
    if data.get("CopyTagsToVolumes") is not None:
        out["copy_tags_to_volumes"] = data["CopyTagsToVolumes"]
    if data.get("DailyAutomaticBackupStartTime") is not None:
        out["daily_automatic_backup_start_time"] = data["DailyAutomaticBackupStartTime"]
    if data.get("DeploymentType") is not None:
        import capo_fsx.types.open_zfs_deployment_type

        out["deployment_type"] = (
            capo_fsx.types.open_zfs_deployment_type._deserialize_aws_json_1_1(
                data["DeploymentType"]
            )
        )
    if data.get("ThroughputCapacity") is not None:
        out["throughput_capacity"] = data["ThroughputCapacity"]
    if data.get("WeeklyMaintenanceStartTime") is not None:
        out["weekly_maintenance_start_time"] = data["WeeklyMaintenanceStartTime"]
    if data.get("DiskIopsConfiguration") is not None:
        import capo_fsx.types.disk_iops_configuration

        out["disk_iops_configuration"] = (
            capo_fsx.types.disk_iops_configuration._deserialize_aws_json_1_1(
                data["DiskIopsConfiguration"]
            )
        )
    if data.get("RootVolumeId") is not None:
        out["root_volume_id"] = data["RootVolumeId"]
    if data.get("PreferredSubnetId") is not None:
        out["preferred_subnet_id"] = data["PreferredSubnetId"]
    if data.get("EndpointIpAddressRange") is not None:
        out["endpoint_ip_address_range"] = data["EndpointIpAddressRange"]
    if data.get("EndpointIpv6AddressRange") is not None:
        out["endpoint_ipv6_address_range"] = data["EndpointIpv6AddressRange"]
    if data.get("RouteTableIds") is not None:
        import capo_fsx.types.route_table_ids

        out["route_table_ids"] = (
            capo_fsx.types.route_table_ids._deserialize_aws_json_1_1(
                data["RouteTableIds"]
            )
        )
    if data.get("EndpointIpAddress") is not None:
        out["endpoint_ip_address"] = data["EndpointIpAddress"]
    if data.get("EndpointIpv6Address") is not None:
        out["endpoint_ipv6_address"] = data["EndpointIpv6Address"]
    if data.get("ReadCacheConfiguration") is not None:
        import capo_fsx.types.open_zfs_read_cache_configuration

        out["read_cache_configuration"] = (
            capo_fsx.types.open_zfs_read_cache_configuration._deserialize_aws_json_1_1(
                data["ReadCacheConfiguration"]
            )
        )
    return out
