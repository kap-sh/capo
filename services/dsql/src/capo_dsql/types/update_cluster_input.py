"""Generated from Smithy shape ``com.amazonaws.dsql#UpdateClusterInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dsql.types.client_token
    import capo_dsql.types.cluster_id
    import capo_dsql.types.deletion_protection_enabled
    import capo_dsql.types.kms_encryption_key
    import capo_dsql.types.metric_group_request_list
    import capo_dsql.types.multi_region_properties
    import capo_dsql.types.recovery_period_in_days
    import capo_dsql.types.version_entry_request_list


class UpdateClusterInput(TypedDict, closed=True):
    identifier: "capo_dsql.types.cluster_id.ClusterId"
    """<p>The ID of the cluster you want to update.</p>"""
    deletion_protection_enabled: NotRequired[
        "capo_dsql.types.deletion_protection_enabled.DeletionProtectionEnabled"
    ]
    """<p>Specifies whether to enable deletion protection in your cluster.</p>"""
    kms_encryption_key: NotRequired[
        "capo_dsql.types.kms_encryption_key.KmsEncryptionKey"
    ]
    """<p>The KMS key that encrypts and protects the data on your cluster. You can specify the ARN, ID, or alias of an existing key or have Amazon Web Services create a default key for you.</p> <p>To switch to the key owned by Amazon Web Services, specify the reserved value <code>AWS_OWNED_KMS_KEY</code>.</p>"""
    client_token: NotRequired["capo_dsql.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. Idempotency ensures that an API request completes only once. With an idempotent request, if the original request completes successfully. The subsequent retries with the same client token return the result from the original successful request and they have no additional effect.</p> <p>If you don't specify a client token, the Amazon Web Services SDK automatically generates one.</p>"""
    multi_region_properties: NotRequired[
        "capo_dsql.types.multi_region_properties.MultiRegionProperties"
    ]
    """<p>The new multi-Region cluster configuration settings to be applied during an update operation.</p>"""
    recovery_period_in_days: NotRequired[
        "capo_dsql.types.recovery_period_in_days.RecoveryPeriodInDays"
    ]
    """<p>The number of days that you can recover the cluster to an earlier point in time. To opt the cluster out of point-in-time recovery, specify 0. If you omit this parameter, the recovery period doesn't change.</p> <p>You can't specify a value greater than 0 for an ephemeral cluster.</p>"""
    metric_groups: NotRequired[
        "capo_dsql.types.metric_group_request_list.MetricGroupRequestList"
    ]
    """<p>The complete set of metric groups to enable for advanced monitoring on the cluster. This list replaces the current set, so any metric group that you don't include is disabled. To disable all metric groups, specify an empty list (<code>[]</code>). If you omit this parameter, the current setting doesn't change.</p> <p>To view the metric groups enabled on a cluster, use <i>GetCluster</i>.</p>"""
    versions: NotRequired[
        "capo_dsql.types.version_entry_request_list.VersionEntryRequestList"
    ]
    """<p>The complete list of major versions for the cluster, with the action for each version. This list replaces the current list. If you omit this parameter, the versions don't change.</p> <p>You can specify <code>versions</code> only for a cluster that has the <code>version-upgrades</code> early-access feature. To enable this feature, specify it in <code>earlyAccess</code> when you create the cluster with <i>CreateCluster</i>. You can't add it later. For more information, see <a href="https://docs.aws.amazon.com/aurora-dsql/latest/userguide/ephemeral-clusters.html">Early-access features and ephemeral clusters in Aurora DSQL</a> in the <i>Aurora DSQL User Guide</i>.</p> <p>The list can contain at most two versions. Each version can appear only once, and exactly one version must have the <code>DEFAULT</code> action. Use this parameter to do the following:</p> <ul> <li> <p>To start an upgrade, keep the current version as <code>DEFAULT</code> and add the new version with the <code>ALLOW</code> action. You can't add a new version as <code>DEFAULT</code>.</p> </li> <li> <p>To make the new version the default for new connections, specify <code>DEFAULT</code> for the new version and <code>ALLOW</code> for the previous version.</p> </li> <li> <p>To retire the previous version, specify <code>DRAIN</code> for it. After the drain is complete, specify <code>DECOMMISSION</code>. You can't undo <code>DECOMMISSION</code>. After the decommission is complete, <i>GetCluster</i> continues to return the most recently decommissioned version, with the <code>DECOMMISSION</code> action and the <code>COMPLETE</code> status.</p> </li> <li> <p>To cancel an upgrade, omit the new version from the list. You can't specify <code>CANCEL</code>.</p> </li> </ul> <p> <i>UpdateCluster</i> returns before the change is complete. To view the action and status of each version, use <i>GetCluster</i>.</p> <p>For more information, see <a href="https://docs.aws.amazon.com/aurora-dsql/latest/userguide/version-upgrade.html">Upgrading cluster versions in Aurora DSQL</a> in the <i>Aurora DSQL User Guide</i>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateClusterInput) -> dict:
    out: dict = {}
    if "deletion_protection_enabled" in value:
        out["deletionProtectionEnabled"] = value["deletion_protection_enabled"]
    if "kms_encryption_key" in value:
        out["kmsEncryptionKey"] = value["kms_encryption_key"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "multi_region_properties" in value:
        import capo_dsql.types.multi_region_properties

        out["multiRegionProperties"] = (
            capo_dsql.types.multi_region_properties._serialize_json(
                value["multi_region_properties"]
            )
        )
    if "recovery_period_in_days" in value:
        out["recoveryPeriodInDays"] = value["recovery_period_in_days"]
    if "metric_groups" in value:
        import capo_dsql.types.metric_group_request_list

        out["metricGroups"] = capo_dsql.types.metric_group_request_list._serialize_json(
            value["metric_groups"]
        )
    if "versions" in value:
        import capo_dsql.types.version_entry_request_list

        out["versions"] = capo_dsql.types.version_entry_request_list._serialize_json(
            value["versions"]
        )
    return out
