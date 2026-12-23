"""Generated from Smithy shape ``com.amazonaws.dsql#CreateClusterInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.bypass_policy_lockout_safety_check
    import capo_dsql.types.client_token
    import capo_dsql.types.cluster_source
    import capo_dsql.types.deletion_protection_enabled
    import capo_dsql.types.early_access_feature_list
    import capo_dsql.types.ephemeral_duration
    import capo_dsql.types.kms_encryption_key
    import capo_dsql.types.metric_group_request_list
    import capo_dsql.types.multi_region_properties
    import capo_dsql.types.policy_document
    import capo_dsql.types.recovery_period_in_days
    import capo_dsql.types.tag_map
    import capo_dsql.types.version_list


class CreateClusterInput(TypedDict, closed=True):
    deletion_protection_enabled: NotRequired[
        "capo_dsql.types.deletion_protection_enabled.DeletionProtectionEnabled"
    ]
    """<p>If enabled, you can't delete your cluster. You must first disable this property before you can delete your cluster.</p>"""
    kms_encryption_key: NotRequired[
        "capo_dsql.types.kms_encryption_key.KmsEncryptionKey"
    ]
    """<p>The KMS key that encrypts and protects the data on your cluster. You can specify the ARN, ID, or alias of an existing key or have Amazon Web Services create a default key for you.</p>"""
    tags: NotRequired["capo_dsql.types.tag_map.TagMap"]
    """<p>A map of key and value pairs to use to tag your cluster.</p>"""
    client_token: NotRequired["capo_dsql.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully, the subsequent retries with the same client token return the result from the original successful request and they have no additional effect.</p> <p>If you don't specify a client token, the Amazon Web Services SDK automatically generates one.</p>"""
    multi_region_properties: NotRequired[
        "capo_dsql.types.multi_region_properties.MultiRegionProperties"
    ]
    """<p>Specifies the multi-Region cluster configuration for the new cluster, such as the <code>multiRegionEnabled</code> setting, a witness Region, or a set of peer clusters. The members you provide depend on the cluster's topology.</p>"""
    policy: NotRequired["capo_dsql.types.policy_document.PolicyDocument"]
    """<p>An optional resource-based policy document in JSON format that defines access permissions for the cluster.</p>"""
    recovery_period_in_days: NotRequired[
        "capo_dsql.types.recovery_period_in_days.RecoveryPeriodInDays"
    ]
    """<p>The number of days that you can recover the cluster to an earlier point in time. To opt the cluster out of point-in-time recovery, specify 0.</p> <p>If you don't specify <code>recoveryPeriodInDays</code> and you create a new cluster, it defaults to 0. If you create a cluster from a source and don't specify it, the new cluster copies the source cluster's recovery period, unless the new cluster is ephemeral.</p> <p>You can't recover an ephemeral cluster to an earlier point in time. If you specify <code>ephemeral</code>, the recovery period is 0, even if you create the cluster from a source cluster that has a recovery period. If you specify <code>ephemeral</code> and a <code>recoveryPeriodInDays</code> greater than 0, the request fails.</p>"""
    source: NotRequired["capo_dsql.types.cluster_source.ClusterSource"]
    """<p>The data to create the cluster from. To create a cluster from a source cluster's data at a point in time, specify <code>pointInTime</code>. If you omit this parameter, the cluster is created empty.</p> <p>Creating a cluster from a source doesn't change the source cluster. The new cluster is <code>CREATING</code> until its data is restored. While it is, <i>GetCluster</i> returns its progress in <code>creationProgressPercent</code>.</p> <p>To create an ephemeral copy of the source cluster, also specify <code>ephemeral</code> and <code>earlyAccess</code>.</p> <p>To create a multi-Region cluster from a multi-Region source, call <i>CreateCluster</i> in each Region with that Region's source cluster and the same point in time, then peer the new clusters. If the Regions don't agree on the source, the clusters fail when they peer, and <i>GetCluster</i> returns the reason in <code>statusReason</code>.</p>"""
    metric_groups: NotRequired[
        "capo_dsql.types.metric_group_request_list.MetricGroupRequestList"
    ]
    """<p>The metric groups to enable for advanced monitoring on the cluster. Advanced monitoring collects detailed database metrics and logs to help you analyze and resolve performance issues. If you omit this parameter, no metric groups are enabled.</p>"""
    bypass_policy_lockout_safety_check: NotRequired[
        "capo_dsql.types.bypass_policy_lockout_safety_check.BypassPolicyLockoutSafetyCheck"
    ]
    """<p>An optional field that controls whether to bypass the lockout prevention check. When set to true, this parameter allows you to apply a policy that might lock you out of the cluster. Use with caution.</p>"""
    ephemeral: NotRequired["capo_dsql.types.ephemeral_duration.EphemeralDuration"]
    """<p>The amount of time that the cluster exists before Aurora DSQL deletes it automatically, as an ISO 8601 duration such as <code>PT12H</code> or <code>P3D</code>. The maximum is 7 days (<code>P7D</code>). If you omit this parameter, the cluster isn't ephemeral.</p> <p>If you specify <code>ephemeral</code>, you must also specify at least one feature in <code>earlyAccess</code>. You can't create an ephemeral multi-Region cluster, and you can't change how long an ephemeral cluster exists after you create it.</p> <p>You can't recover an ephemeral cluster to an earlier point in time. Its recovery period is 0, even if you create it from a source cluster that has a recovery period. If you specify <code>ephemeral</code> and a <code>recoveryPeriodInDays</code> greater than 0, the request fails.</p>"""
    early_access: NotRequired[
        "capo_dsql.types.early_access_feature_list.EarlyAccessFeatureList"
    ]
    """<p>The early-access features to enable for the cluster. Each feature can appear only once. For example:</p> <dl> <dt>version-upgrades</dt> <dd> <p>Makes the cluster eligible for a major version upgrade. To upgrade the cluster, use the Aurora DSQL console.</p> </dd> <dt>preview-versions</dt> <dd> <p>You can create the cluster on a preview major version. You must specify the preview version in <code>versions</code>.</p> </dd> </dl> <p>Both <code>version-upgrades</code> and <code>preview-versions</code> require an ephemeral cluster, so you must also specify <code>ephemeral</code>:</p> <ul> <li> <p>To create an ephemeral cluster on a preview version, specify <code>ephemeral</code>, <code>preview-versions</code> in <code>earlyAccess</code>, and one preview version in <code>versions</code>.</p> </li> <li> <p>To create an ephemeral cluster from a source, specify <code>ephemeral</code> and <code>version-upgrades</code> in <code>earlyAccess</code>, and omit <code>versions</code>. You can't specify <code>preview-versions</code> together with <code>source</code>.</p> </li> </ul> <p>You can't add or remove early-access features after you create the cluster.</p>"""
    versions: NotRequired["capo_dsql.types.version_list.VersionList"]
    """<p>The major version to create the cluster on. Specify one version. If you omit this parameter, Aurora DSQL chooses the version.</p> <p>To create a cluster on a preview version, such as <code>MVR.2026.1</code>, also specify <code>preview-versions</code> in <code>earlyAccess</code> and a duration in <code>ephemeral</code>.</p> <p>You can't specify <code>versions</code> together with <code>source</code>. A cluster that you create from a source uses the source cluster's version.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateClusterInput) -> dict:
    out: dict = {}
    if "deletion_protection_enabled" in value:
        out["deletionProtectionEnabled"] = value["deletion_protection_enabled"]
    if "kms_encryption_key" in value:
        out["kmsEncryptionKey"] = value["kms_encryption_key"]
    if "tags" in value:
        import capo_dsql.types.tag_map

        out["tags"] = capo_dsql.types.tag_map.serialize_json(value["tags"])
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "multi_region_properties" in value:
        import capo_dsql.types.multi_region_properties

        out["multiRegionProperties"] = (
            capo_dsql.types.multi_region_properties.serialize_json(
                value["multi_region_properties"]
            )
        )
    if "policy" in value:
        out["policy"] = value["policy"]
    if "recovery_period_in_days" in value:
        out["recoveryPeriodInDays"] = value["recovery_period_in_days"]
    if "source" in value:
        import capo_dsql.types.cluster_source

        out["source"] = capo_dsql.types.cluster_source.serialize_json(value["source"])
    if "metric_groups" in value:
        import capo_dsql.types.metric_group_request_list

        out["metricGroups"] = capo_dsql.types.metric_group_request_list.serialize_json(
            value["metric_groups"]
        )
    if "bypass_policy_lockout_safety_check" in value:
        out["bypassPolicyLockoutSafetyCheck"] = value[
            "bypass_policy_lockout_safety_check"
        ]
    if "ephemeral" in value:
        out["ephemeral"] = value["ephemeral"]
    if "early_access" in value:
        import capo_dsql.types.early_access_feature_list

        out["earlyAccess"] = capo_dsql.types.early_access_feature_list.serialize_json(
            value["early_access"]
        )
    if "versions" in value:
        import capo_dsql.types.version_list

        out["versions"] = capo_dsql.types.version_list.serialize_json(value["versions"])
    return out


def deserialize_json(data: dict) -> CreateClusterInput:
    out: CreateClusterInput = {}  # type: ignore[typeddict-item]
    if data.get("deletionProtectionEnabled") is not None:
        out["deletion_protection_enabled"] = data["deletionProtectionEnabled"]
    if data.get("kmsEncryptionKey") is not None:
        out["kms_encryption_key"] = data["kmsEncryptionKey"]
    if data.get("tags") is not None:
        import capo_dsql.types.tag_map

        out["tags"] = capo_dsql.types.tag_map.deserialize_json(data["tags"])
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("multiRegionProperties") is not None:
        import capo_dsql.types.multi_region_properties

        out["multi_region_properties"] = (
            capo_dsql.types.multi_region_properties.deserialize_json(
                data["multiRegionProperties"]
            )
        )
    if data.get("policy") is not None:
        out["policy"] = data["policy"]
    if data.get("recoveryPeriodInDays") is not None:
        out["recovery_period_in_days"] = data["recoveryPeriodInDays"]
    if data.get("source") is not None:
        import capo_dsql.types.cluster_source

        out["source"] = capo_dsql.types.cluster_source.deserialize_json(data["source"])
    if data.get("metricGroups") is not None:
        import capo_dsql.types.metric_group_request_list

        out["metric_groups"] = (
            capo_dsql.types.metric_group_request_list.deserialize_json(
                data["metricGroups"]
            )
        )
    if data.get("bypassPolicyLockoutSafetyCheck") is not None:
        out["bypass_policy_lockout_safety_check"] = data[
            "bypassPolicyLockoutSafetyCheck"
        ]
    if data.get("ephemeral") is not None:
        out["ephemeral"] = data["ephemeral"]
    if data.get("earlyAccess") is not None:
        import capo_dsql.types.early_access_feature_list

        out["early_access"] = (
            capo_dsql.types.early_access_feature_list.deserialize_json(
                data["earlyAccess"]
            )
        )
    if data.get("versions") is not None:
        import capo_dsql.types.version_list

        out["versions"] = capo_dsql.types.version_list.deserialize_json(
            data["versions"]
        )
    return out
