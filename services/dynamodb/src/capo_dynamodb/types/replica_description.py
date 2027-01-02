"""Generated from Smithy shape ``com.amazonaws.dynamodb#ReplicaDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.date
    import capo_dynamodb.types.global_table_settings_replication_mode
    import capo_dynamodb.types.kms_master_key_id
    import capo_dynamodb.types.on_demand_throughput_override
    import capo_dynamodb.types.provisioned_throughput_override
    import capo_dynamodb.types.region_name
    import capo_dynamodb.types.replica_global_secondary_index_description_list
    import capo_dynamodb.types.replica_status
    import capo_dynamodb.types.replica_status_description
    import capo_dynamodb.types.replica_status_percent_progress
    import capo_dynamodb.types.string
    import capo_dynamodb.types.table_class_summary
    import capo_dynamodb.types.table_warm_throughput_description


class ReplicaDescription(TypedDict, closed=True):
    region_name: NotRequired["capo_dynamodb.types.region_name.RegionName"]
    """<p>The name of the Region.</p>"""
    replica_status: NotRequired["capo_dynamodb.types.replica_status.ReplicaStatus"]
    """<p>The current state of the replica:</p> <ul> <li> <p> <code>CREATING</code> - The replica is being created.</p> </li> <li> <p> <code>UPDATING</code> - The replica is being updated.</p> </li> <li> <p> <code>DELETING</code> - The replica is being deleted.</p> </li> <li> <p> <code>ACTIVE</code> - The replica is ready for use.</p> </li> <li> <p> <code>REGION_DISABLED</code> - The replica is inaccessible because the Amazon Web Services Region has been disabled.</p> <note> <p>If the Amazon Web Services Region remains inaccessible for more than 20 hours, DynamoDB will remove this replica from the replication group. The replica will not be deleted and replication will stop from and to this region.</p> </note> </li> <li> <p> <code>INACCESSIBLE_ENCRYPTION_CREDENTIALS </code> - The KMS key used to encrypt the table is inaccessible.</p> <note> <p>If the KMS key remains inaccessible for more than 20 hours, DynamoDB will remove this replica from the replication group. The replica will not be deleted and replication will stop from and to this region.</p> </note> </li> </ul>"""
    replica_arn: NotRequired["capo_dynamodb.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the global table replica.</p>"""
    replica_status_description: NotRequired[
        "capo_dynamodb.types.replica_status_description.ReplicaStatusDescription"
    ]
    """<p>Detailed information about the replica status.</p>"""
    replica_status_percent_progress: NotRequired[
        "capo_dynamodb.types.replica_status_percent_progress.ReplicaStatusPercentProgress"
    ]
    """<p>Specifies the progress of a Create, Update, or Delete action on the replica as a percentage.</p>"""
    kms_master_key_id: NotRequired[
        "capo_dynamodb.types.kms_master_key_id.KMSMasterKeyId"
    ]
    """<p>The KMS key of the replica that will be used for KMS encryption.</p>"""
    provisioned_throughput_override: NotRequired[
        "capo_dynamodb.types.provisioned_throughput_override.ProvisionedThroughputOverride"
    ]
    """<p>Replica-specific provisioned throughput. If not described, uses the source table's provisioned throughput settings.</p>"""
    on_demand_throughput_override: NotRequired[
        "capo_dynamodb.types.on_demand_throughput_override.OnDemandThroughputOverride"
    ]
    """<p>Overrides the maximum on-demand throughput settings for the specified replica table.</p>"""
    warm_throughput: NotRequired[
        "capo_dynamodb.types.table_warm_throughput_description.TableWarmThroughputDescription"
    ]
    """<p>Represents the warm throughput value for this replica.</p>"""
    global_secondary_indexes: NotRequired[
        "capo_dynamodb.types.replica_global_secondary_index_description_list.ReplicaGlobalSecondaryIndexDescriptionList"
    ]
    """<p>Replica-specific global secondary index settings.</p>"""
    replica_inaccessible_date_time: NotRequired["capo_dynamodb.types.date.Date"]
    """<p>The time at which the replica was first detected as inaccessible. To determine cause of inaccessibility check the <code>ReplicaStatus</code> property.</p>"""
    replica_table_class_summary: NotRequired[
        "capo_dynamodb.types.table_class_summary.TableClassSummary"
    ]
    global_table_settings_replication_mode: NotRequired[
        "capo_dynamodb.types.global_table_settings_replication_mode.GlobalTableSettingsReplicationMode"
    ]
    """<p>Indicates one of the settings synchronization modes for the global table replica:</p> <ul> <li> <p> <code>ENABLED</code>: Indicates that the settings synchronization mode for the global table replica is enabled.</p> </li> <li> <p> <code>DISABLED</code>: Indicates that the settings synchronization mode for the global table replica is disabled.</p> </li> <li> <p> <code>ENABLED_WITH_OVERRIDES</code>: This mode is set by default for a same account global table. Indicates that certain global table settings can be overridden.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ReplicaDescription:
    out: ReplicaDescription = {}  # type: ignore[typeddict-item]
    if data.get("RegionName") is not None:
        out["region_name"] = data["RegionName"]
    if data.get("ReplicaStatus") is not None:
        import capo_dynamodb.types.replica_status

        out["replica_status"] = (
            capo_dynamodb.types.replica_status._deserialize_aws_json_1_0(
                data["ReplicaStatus"]
            )
        )
    if data.get("ReplicaArn") is not None:
        out["replica_arn"] = data["ReplicaArn"]
    if data.get("ReplicaStatusDescription") is not None:
        out["replica_status_description"] = data["ReplicaStatusDescription"]
    if data.get("ReplicaStatusPercentProgress") is not None:
        out["replica_status_percent_progress"] = data["ReplicaStatusPercentProgress"]
    if data.get("KMSMasterKeyId") is not None:
        out["kms_master_key_id"] = data["KMSMasterKeyId"]
    if data.get("ProvisionedThroughputOverride") is not None:
        import capo_dynamodb.types.provisioned_throughput_override

        out["provisioned_throughput_override"] = (
            capo_dynamodb.types.provisioned_throughput_override._deserialize_aws_json_1_0(
                data["ProvisionedThroughputOverride"]
            )
        )
    if data.get("OnDemandThroughputOverride") is not None:
        import capo_dynamodb.types.on_demand_throughput_override

        out["on_demand_throughput_override"] = (
            capo_dynamodb.types.on_demand_throughput_override._deserialize_aws_json_1_0(
                data["OnDemandThroughputOverride"]
            )
        )
    if data.get("WarmThroughput") is not None:
        import capo_dynamodb.types.table_warm_throughput_description

        out["warm_throughput"] = (
            capo_dynamodb.types.table_warm_throughput_description._deserialize_aws_json_1_0(
                data["WarmThroughput"]
            )
        )
    if data.get("GlobalSecondaryIndexes") is not None:
        import capo_dynamodb.types.replica_global_secondary_index_description_list

        out["global_secondary_indexes"] = (
            capo_dynamodb.types.replica_global_secondary_index_description_list._deserialize_aws_json_1_0(
                data["GlobalSecondaryIndexes"]
            )
        )
    if data.get("ReplicaInaccessibleDateTime") is not None:
        import capo_dynamodb.types.date

        out["replica_inaccessible_date_time"] = (
            capo_dynamodb.types.date._deserialize_aws_json_1_0(
                data["ReplicaInaccessibleDateTime"]
            )
        )
    if data.get("ReplicaTableClassSummary") is not None:
        import capo_dynamodb.types.table_class_summary

        out["replica_table_class_summary"] = (
            capo_dynamodb.types.table_class_summary._deserialize_aws_json_1_0(
                data["ReplicaTableClassSummary"]
            )
        )
    if data.get("GlobalTableSettingsReplicationMode") is not None:
        import capo_dynamodb.types.global_table_settings_replication_mode

        out["global_table_settings_replication_mode"] = (
            capo_dynamodb.types.global_table_settings_replication_mode._deserialize_aws_json_1_0(
                data["GlobalTableSettingsReplicationMode"]
            )
        )
    return out
