"""Generated from Smithy shape ``com.amazonaws.elasticache#CreateServerlessCacheRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticache.types.cache_usage_limits
    import capo_elasticache.types.connection_type
    import capo_elasticache.types.integer_optional
    import capo_elasticache.types.integration_request_list
    import capo_elasticache.types.network_type
    import capo_elasticache.types.security_group_ids_list
    import capo_elasticache.types.snapshot_arns_list
    import capo_elasticache.types.string
    import capo_elasticache.types.subnet_ids_list
    import capo_elasticache.types.tag_list


class CreateServerlessCacheRequest(TypedDict, closed=True):
    serverless_cache_name: NotRequired["capo_elasticache.types.string.String"]
    """<p>User-provided identifier for the serverless cache. This parameter is stored as a lowercase string.</p>"""
    description: NotRequired["capo_elasticache.types.string.String"]
    """<p>User-provided description for the serverless cache. The default is NULL, i.e. if no description is provided then an empty string will be returned. The maximum length is 255 characters. </p>"""
    engine: NotRequired["capo_elasticache.types.string.String"]
    """<p>The name of the cache engine to be used for creating the serverless cache.</p>"""
    major_engine_version: NotRequired["capo_elasticache.types.string.String"]
    """<p>The version of the cache engine that will be used to create the serverless cache.</p>"""
    cache_usage_limits: NotRequired[
        "capo_elasticache.types.cache_usage_limits.CacheUsageLimits"
    ]
    """<p>Sets the cache usage limits for storage and ElastiCache Processing Units for the cache.</p>"""
    kms_key_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>ARN of the customer managed key for encrypting the data at rest. If no KMS key is provided, a default service key is used.</p>"""
    security_group_ids: NotRequired[
        "capo_elasticache.types.security_group_ids_list.SecurityGroupIdsList"
    ]
    """<p>A list of the one or more VPC security groups to be associated with the serverless cache. The security group will authorize traffic access for the VPC end-point (private-link). If no other information is given this will be the VPC’s Default Security Group that is associated with the cluster VPC end-point.</p>"""
    snapshot_arns_to_restore: NotRequired[
        "capo_elasticache.types.snapshot_arns_list.SnapshotArnsList"
    ]
    """<p>The ARN(s) of the snapshot that the new serverless cache will be created from. Available for Valkey, Redis OSS and Serverless Memcached only.</p>"""
    tags: NotRequired["capo_elasticache.types.tag_list.TagList"]
    """<p>The list of tags (key, value) pairs to be added to the serverless cache resource. Default is NULL.</p>"""
    user_group_id: NotRequired["capo_elasticache.types.string.String"]
    """<p>The identifier of the UserGroup to be associated with the serverless cache. Available for Valkey and Redis OSS only. Default is NULL.</p>"""
    subnet_ids: NotRequired["capo_elasticache.types.subnet_ids_list.SubnetIdsList"]
    """<p>A list of the identifiers of the subnets where the VPC endpoint for the serverless cache will be deployed. All the subnetIds must belong to the same VPC.</p>"""
    snapshot_retention_limit: NotRequired[
        "capo_elasticache.types.integer_optional.IntegerOptional"
    ]
    """<p>The number of days for which ElastiCache retains automatic snapshots before deleting them. Available for Valkey, Redis OSS and Serverless Memcached only. The maximum value allowed is 35 days.</p>"""
    daily_snapshot_time: NotRequired["capo_elasticache.types.string.String"]
    """<p>The daily time that snapshots will be created from the new serverless cache. By default this number is populated with 0, i.e. no snapshots will be created on an automatic daily basis. Available for Valkey, Redis OSS and Serverless Memcached only.</p>"""
    network_type: NotRequired["capo_elasticache.types.network_type.NetworkType"]
    """<p>The IP protocol version used by the serverless cache. Must be either <code>ipv4</code> | <code>ipv6</code> | <code>dual_stack</code>. <code>ipv6</code> is only supported with IPv6-only subnets. If not specified, defaults to <code>ipv4</code>, unless all provided subnets are IPv6-only, in which case it defaults to <code>ipv6</code>. </p>"""
    connection_type: NotRequired[
        "capo_elasticache.types.connection_type.ConnectionType"
    ]
    """<p>The connection type for the serverless cache. Must be either <code>vpc</code> | <code>public</code>. Use <code>vpc</code> to access the cache through a VPC endpoint, or <code>public</code> to access the cache over the internet. If not specified, defaults to <code>vpc</code>. This value cannot be changed after the serverless cache is created. Setting this to <code>public</code> requires Valkey 9 or above.</p>"""
    integrations: NotRequired[
        "capo_elasticache.types.integration_request_list.IntegrationRequestList"
    ]
    """<p>Which serverless cache integrations to enable. Valid values are:</p> <ul> <li> <p> <code>dynamodb</code> – DynamoDB integration.</p> </li> </ul> <p>DynamoDB integration requires the Valkey engine with a major engine version of 9 or above. If not specified, no integrations are enabled.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateServerlessCacheRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "serverless_cache_name" in value:
        pairs.append(
            (f"{key_prefix}ServerlessCacheName", str(value["serverless_cache_name"]))
        )
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "engine" in value:
        pairs.append((f"{key_prefix}Engine", str(value["engine"])))
    if "major_engine_version" in value:
        pairs.append(
            (f"{key_prefix}MajorEngineVersion", str(value["major_engine_version"]))
        )
    if "cache_usage_limits" in value:
        import capo_elasticache.types.cache_usage_limits

        capo_elasticache.types.cache_usage_limits._serialize_query(
            value["cache_usage_limits"], pairs, f"{key_prefix}CacheUsageLimits"
        )
    if "kms_key_id" in value:
        pairs.append((f"{key_prefix}KmsKeyId", str(value["kms_key_id"])))
    if "security_group_ids" in value:
        import capo_elasticache.types.security_group_ids_list

        capo_elasticache.types.security_group_ids_list._serialize_query(
            value["security_group_ids"], pairs, f"{key_prefix}SecurityGroupIds"
        )
    if "snapshot_arns_to_restore" in value:
        import capo_elasticache.types.snapshot_arns_list

        capo_elasticache.types.snapshot_arns_list._serialize_query(
            value["snapshot_arns_to_restore"],
            pairs,
            f"{key_prefix}SnapshotArnsToRestore",
        )
    if "tags" in value:
        import capo_elasticache.types.tag_list

        capo_elasticache.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
    if "user_group_id" in value:
        pairs.append((f"{key_prefix}UserGroupId", str(value["user_group_id"])))
    if "subnet_ids" in value:
        import capo_elasticache.types.subnet_ids_list

        capo_elasticache.types.subnet_ids_list._serialize_query(
            value["subnet_ids"], pairs, f"{key_prefix}SubnetIds"
        )
    if "snapshot_retention_limit" in value:
        pairs.append(
            (
                f"{key_prefix}SnapshotRetentionLimit",
                str(value["snapshot_retention_limit"]),
            )
        )
    if "daily_snapshot_time" in value:
        pairs.append(
            (f"{key_prefix}DailySnapshotTime", str(value["daily_snapshot_time"]))
        )
    if "network_type" in value:
        import capo_elasticache.types.network_type

        capo_elasticache.types.network_type._serialize_query(
            value["network_type"], pairs, f"{key_prefix}NetworkType"
        )
    if "connection_type" in value:
        import capo_elasticache.types.connection_type

        capo_elasticache.types.connection_type._serialize_query(
            value["connection_type"], pairs, f"{key_prefix}ConnectionType"
        )
    if "integrations" in value:
        import capo_elasticache.types.integration_request_list

        capo_elasticache.types.integration_request_list._serialize_query(
            value["integrations"], pairs, f"{key_prefix}Integrations"
        )
