"""Generated from Smithy shape ``com.amazonaws.memorydb#Cluster``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_memorydb.types.acl_name
    import capo_memorydb.types.az_status
    import capo_memorydb.types.boolean_optional
    import capo_memorydb.types.cluster_pending_updates
    import capo_memorydb.types.data_tiering_status
    import capo_memorydb.types.endpoint
    import capo_memorydb.types.integer_optional
    import capo_memorydb.types.ip_discovery
    import capo_memorydb.types.network_type
    import capo_memorydb.types.security_group_membership_list
    import capo_memorydb.types.shard_list
    import capo_memorydb.types.string


class Cluster(TypedDict, closed=True):
    name: NotRequired["capo_memorydb.types.string.String"]
    """<p>The user-supplied name of the cluster. This identifier is a unique key that identifies a cluster.</p>"""
    description: NotRequired["capo_memorydb.types.string.String"]
    """<p>A description of the cluster</p>"""
    status: NotRequired["capo_memorydb.types.string.String"]
    """<p>The status of the cluster. For example, Available, Updating, Creating.</p>"""
    pending_updates: NotRequired[
        "capo_memorydb.types.cluster_pending_updates.ClusterPendingUpdates"
    ]
    """<p>A group of settings that are currently being applied.</p>"""
    multi_region_cluster_name: NotRequired["capo_memorydb.types.string.String"]
    """<p>The name of the multi-Region cluster that this cluster belongs to.</p>"""
    number_of_shards: NotRequired[
        "capo_memorydb.types.integer_optional.IntegerOptional"
    ]
    """<p>The number of shards in the cluster</p>"""
    shards: NotRequired["capo_memorydb.types.shard_list.ShardList"]
    """<p>A list of shards that are members of the cluster.</p>"""
    availability_mode: NotRequired["capo_memorydb.types.az_status.AZStatus"]
    """<p>Indicates if the cluster has a Multi-AZ configuration (multiaz) or not (singleaz).</p>"""
    cluster_endpoint: NotRequired["capo_memorydb.types.endpoint.Endpoint"]
    """<p>The cluster's configuration endpoint</p>"""
    node_type: NotRequired["capo_memorydb.types.string.String"]
    """<p>The cluster's node type</p>"""
    engine: NotRequired["capo_memorydb.types.string.String"]
    """<p>The name of the engine used by the cluster.</p>"""
    engine_version: NotRequired["capo_memorydb.types.string.String"]
    """<p>The Redis OSS engine version used by the cluster</p>"""
    engine_patch_version: NotRequired["capo_memorydb.types.string.String"]
    """<p>The Redis OSS engine patch version used by the cluster</p>"""
    parameter_group_name: NotRequired["capo_memorydb.types.string.String"]
    """<p>The name of the parameter group used by the cluster</p>"""
    parameter_group_status: NotRequired["capo_memorydb.types.string.String"]
    """<p>The status of the parameter group used by the cluster, for example 'active' or 'applying'.</p>"""
    security_groups: NotRequired[
        "capo_memorydb.types.security_group_membership_list.SecurityGroupMembershipList"
    ]
    """<p>A list of security groups used by the cluster</p>"""
    subnet_group_name: NotRequired["capo_memorydb.types.string.String"]
    """<p>The name of the subnet group used by the cluster</p>"""
    tls_enabled: NotRequired["capo_memorydb.types.boolean_optional.BooleanOptional"]
    """<p>A flag to indicate if In-transit encryption is enabled</p>"""
    kms_key_id: NotRequired["capo_memorydb.types.string.String"]
    """<p>The ID of the KMS key used to encrypt the cluster</p>"""
    arn: NotRequired["capo_memorydb.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the cluster.</p>"""
    sns_topic_arn: NotRequired["capo_memorydb.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the SNS notification topic</p>"""
    sns_topic_status: NotRequired["capo_memorydb.types.string.String"]
    """<p>The SNS topic must be in Active status to receive notifications</p>"""
    snapshot_retention_limit: NotRequired[
        "capo_memorydb.types.integer_optional.IntegerOptional"
    ]
    """<p>The number of days for which MemoryDB retains automatic snapshots before deleting them. For example, if you set SnapshotRetentionLimit to 5, a snapshot that was taken today is retained for 5 days before being deleted.</p>"""
    maintenance_window: NotRequired["capo_memorydb.types.string.String"]
    """<p>Specifies the weekly time range during which maintenance on the cluster is performed. It is specified as a range in the format ddd:hh24:mi-ddd:hh24:mi (24H Clock UTC). The minimum maintenance window is a 60 minute period. </p>"""
    snapshot_window: NotRequired["capo_memorydb.types.string.String"]
    """<p>The daily time range (in UTC) during which MemoryDB begins taking a daily snapshot of your shard. Example: 05:00-09:00 If you do not specify this parameter, MemoryDB automatically chooses an appropriate time range.</p>"""
    acl_name: NotRequired["capo_memorydb.types.acl_name.ACLName"]
    """<p>The name of the Access Control List associated with this cluster.</p>"""
    auto_minor_version_upgrade: NotRequired[
        "capo_memorydb.types.boolean_optional.BooleanOptional"
    ]
    """<p>When set to true, the cluster will automatically receive minor engine version upgrades after launch.</p>"""
    data_tiering: NotRequired[
        "capo_memorydb.types.data_tiering_status.DataTieringStatus"
    ]
    """<p>Enables data tiering. Data tiering is only supported for clusters using the r6gd node type. This parameter must be set when using r6gd nodes. For more information, see <a href="https://docs.aws.amazon.com/memorydb/latest/devguide/data-tiering.html">Data tiering</a>.</p>"""
    network_type: NotRequired["capo_memorydb.types.network_type.NetworkType"]
    """<p>The IP address type for the cluster. Returns 'ipv4' for IPv4 only, 'ipv6' for IPv6 only, or 'dual-stack' if the cluster supports both IPv4 and IPv6 addressing.</p>"""
    ip_discovery: NotRequired["capo_memorydb.types.ip_discovery.IpDiscovery"]
    """<p>The mechanism that the cluster uses to discover IP addresses. Returns 'ipv4' when DNS endpoints resolve to IPv4 addresses, or 'ipv6' when DNS endpoints resolve to IPv6 addresses.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Cluster:
    out: Cluster = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("PendingUpdates") is not None:
        import capo_memorydb.types.cluster_pending_updates

        out["pending_updates"] = (
            capo_memorydb.types.cluster_pending_updates._deserialize_aws_json_1_1(
                data["PendingUpdates"]
            )
        )
    if data.get("MultiRegionClusterName") is not None:
        out["multi_region_cluster_name"] = data["MultiRegionClusterName"]
    if data.get("NumberOfShards") is not None:
        out["number_of_shards"] = data["NumberOfShards"]
    if data.get("Shards") is not None:
        import capo_memorydb.types.shard_list

        out["shards"] = capo_memorydb.types.shard_list._deserialize_aws_json_1_1(
            data["Shards"]
        )
    if data.get("AvailabilityMode") is not None:
        import capo_memorydb.types.az_status

        out["availability_mode"] = (
            capo_memorydb.types.az_status._deserialize_aws_json_1_1(
                data["AvailabilityMode"]
            )
        )
    if data.get("ClusterEndpoint") is not None:
        import capo_memorydb.types.endpoint

        out["cluster_endpoint"] = (
            capo_memorydb.types.endpoint._deserialize_aws_json_1_1(
                data["ClusterEndpoint"]
            )
        )
    if data.get("NodeType") is not None:
        out["node_type"] = data["NodeType"]
    if data.get("Engine") is not None:
        out["engine"] = data["Engine"]
    if data.get("EngineVersion") is not None:
        out["engine_version"] = data["EngineVersion"]
    if data.get("EnginePatchVersion") is not None:
        out["engine_patch_version"] = data["EnginePatchVersion"]
    if data.get("ParameterGroupName") is not None:
        out["parameter_group_name"] = data["ParameterGroupName"]
    if data.get("ParameterGroupStatus") is not None:
        out["parameter_group_status"] = data["ParameterGroupStatus"]
    if data.get("SecurityGroups") is not None:
        import capo_memorydb.types.security_group_membership_list

        out["security_groups"] = (
            capo_memorydb.types.security_group_membership_list._deserialize_aws_json_1_1(
                data["SecurityGroups"]
            )
        )
    if data.get("SubnetGroupName") is not None:
        out["subnet_group_name"] = data["SubnetGroupName"]
    if data.get("TLSEnabled") is not None:
        out["tls_enabled"] = data["TLSEnabled"]
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    if data.get("SnsTopicArn") is not None:
        out["sns_topic_arn"] = data["SnsTopicArn"]
    if data.get("SnsTopicStatus") is not None:
        out["sns_topic_status"] = data["SnsTopicStatus"]
    if data.get("SnapshotRetentionLimit") is not None:
        out["snapshot_retention_limit"] = data["SnapshotRetentionLimit"]
    if data.get("MaintenanceWindow") is not None:
        out["maintenance_window"] = data["MaintenanceWindow"]
    if data.get("SnapshotWindow") is not None:
        out["snapshot_window"] = data["SnapshotWindow"]
    if data.get("ACLName") is not None:
        out["acl_name"] = data["ACLName"]
    if data.get("AutoMinorVersionUpgrade") is not None:
        out["auto_minor_version_upgrade"] = data["AutoMinorVersionUpgrade"]
    if data.get("DataTiering") is not None:
        import capo_memorydb.types.data_tiering_status

        out["data_tiering"] = (
            capo_memorydb.types.data_tiering_status._deserialize_aws_json_1_1(
                data["DataTiering"]
            )
        )
    if data.get("NetworkType") is not None:
        import capo_memorydb.types.network_type

        out["network_type"] = (
            capo_memorydb.types.network_type._deserialize_aws_json_1_1(
                data["NetworkType"]
            )
        )
    if data.get("IpDiscovery") is not None:
        import capo_memorydb.types.ip_discovery

        out["ip_discovery"] = (
            capo_memorydb.types.ip_discovery._deserialize_aws_json_1_1(
                data["IpDiscovery"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Cluster:
    out: Cluster = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("PendingUpdates") is not None:
        import capo_memorydb.types.cluster_pending_updates

        out["pending_updates"] = (
            capo_memorydb.types.cluster_pending_updates._deserialize_cbor(
                data["PendingUpdates"]
            )
        )
    if data.get("MultiRegionClusterName") is not None:
        out["multi_region_cluster_name"] = data["MultiRegionClusterName"]
    if data.get("NumberOfShards") is not None:
        out["number_of_shards"] = data["NumberOfShards"]
    if data.get("Shards") is not None:
        import capo_memorydb.types.shard_list

        out["shards"] = capo_memorydb.types.shard_list._deserialize_cbor(data["Shards"])
    if data.get("AvailabilityMode") is not None:
        import capo_memorydb.types.az_status

        out["availability_mode"] = capo_memorydb.types.az_status._deserialize_cbor(
            data["AvailabilityMode"]
        )
    if data.get("ClusterEndpoint") is not None:
        import capo_memorydb.types.endpoint

        out["cluster_endpoint"] = capo_memorydb.types.endpoint._deserialize_cbor(
            data["ClusterEndpoint"]
        )
    if data.get("NodeType") is not None:
        out["node_type"] = data["NodeType"]
    if data.get("Engine") is not None:
        out["engine"] = data["Engine"]
    if data.get("EngineVersion") is not None:
        out["engine_version"] = data["EngineVersion"]
    if data.get("EnginePatchVersion") is not None:
        out["engine_patch_version"] = data["EnginePatchVersion"]
    if data.get("ParameterGroupName") is not None:
        out["parameter_group_name"] = data["ParameterGroupName"]
    if data.get("ParameterGroupStatus") is not None:
        out["parameter_group_status"] = data["ParameterGroupStatus"]
    if data.get("SecurityGroups") is not None:
        import capo_memorydb.types.security_group_membership_list

        out["security_groups"] = (
            capo_memorydb.types.security_group_membership_list._deserialize_cbor(
                data["SecurityGroups"]
            )
        )
    if data.get("SubnetGroupName") is not None:
        out["subnet_group_name"] = data["SubnetGroupName"]
    if data.get("TLSEnabled") is not None:
        out["tls_enabled"] = data["TLSEnabled"]
    if data.get("KmsKeyId") is not None:
        out["kms_key_id"] = data["KmsKeyId"]
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    if data.get("SnsTopicArn") is not None:
        out["sns_topic_arn"] = data["SnsTopicArn"]
    if data.get("SnsTopicStatus") is not None:
        out["sns_topic_status"] = data["SnsTopicStatus"]
    if data.get("SnapshotRetentionLimit") is not None:
        out["snapshot_retention_limit"] = data["SnapshotRetentionLimit"]
    if data.get("MaintenanceWindow") is not None:
        out["maintenance_window"] = data["MaintenanceWindow"]
    if data.get("SnapshotWindow") is not None:
        out["snapshot_window"] = data["SnapshotWindow"]
    if data.get("ACLName") is not None:
        out["acl_name"] = data["ACLName"]
    if data.get("AutoMinorVersionUpgrade") is not None:
        out["auto_minor_version_upgrade"] = data["AutoMinorVersionUpgrade"]
    if data.get("DataTiering") is not None:
        import capo_memorydb.types.data_tiering_status

        out["data_tiering"] = capo_memorydb.types.data_tiering_status._deserialize_cbor(
            data["DataTiering"]
        )
    if data.get("NetworkType") is not None:
        import capo_memorydb.types.network_type

        out["network_type"] = capo_memorydb.types.network_type._deserialize_cbor(
            data["NetworkType"]
        )
    if data.get("IpDiscovery") is not None:
        import capo_memorydb.types.ip_discovery

        out["ip_discovery"] = capo_memorydb.types.ip_discovery._deserialize_cbor(
            data["IpDiscovery"]
        )
    return out
