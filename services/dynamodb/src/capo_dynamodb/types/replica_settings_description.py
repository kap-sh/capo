"""Generated from Smithy shape ``com.amazonaws.dynamodb#ReplicaSettingsDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.auto_scaling_settings_description
    import capo_dynamodb.types.billing_mode_summary
    import capo_dynamodb.types.non_negative_long_object
    import capo_dynamodb.types.region_name
    import capo_dynamodb.types.replica_global_secondary_index_settings_description_list
    import capo_dynamodb.types.replica_status
    import capo_dynamodb.types.table_class_summary


class ReplicaSettingsDescription(TypedDict, closed=True):
    region_name: "capo_dynamodb.types.region_name.RegionName"
    """<p>The Region name of the replica.</p>"""
    replica_status: NotRequired["capo_dynamodb.types.replica_status.ReplicaStatus"]
    """<p>The current state of the Region:</p> <ul> <li> <p> <code>CREATING</code> - The Region is being created.</p> </li> <li> <p> <code>UPDATING</code> - The Region is being updated.</p> </li> <li> <p> <code>DELETING</code> - The Region is being deleted.</p> </li> <li> <p> <code>ACTIVE</code> - The Region is ready for use.</p> </li> </ul>"""
    replica_billing_mode_summary: NotRequired[
        "capo_dynamodb.types.billing_mode_summary.BillingModeSummary"
    ]
    """<p>The read/write capacity mode of the replica.</p>"""
    replica_provisioned_read_capacity_units: NotRequired[
        "capo_dynamodb.types.non_negative_long_object.NonNegativeLongObject"
    ]
    """<p>The maximum number of strongly consistent reads consumed per second before DynamoDB returns a <code>ThrottlingException</code>. For more information, see <a href="https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithTables.html#ProvisionedThroughput">Specifying Read and Write Requirements</a> in the <i>Amazon DynamoDB Developer Guide</i>. </p>"""
    replica_provisioned_read_capacity_auto_scaling_settings: NotRequired[
        "capo_dynamodb.types.auto_scaling_settings_description.AutoScalingSettingsDescription"
    ]
    """<p>Auto scaling settings for a global table replica's read capacity units.</p>"""
    replica_provisioned_write_capacity_units: NotRequired[
        "capo_dynamodb.types.non_negative_long_object.NonNegativeLongObject"
    ]
    """<p>The maximum number of writes consumed per second before DynamoDB returns a <code>ThrottlingException</code>. For more information, see <a href="https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithTables.html#ProvisionedThroughput">Specifying Read and Write Requirements</a> in the <i>Amazon DynamoDB Developer Guide</i>.</p>"""
    replica_provisioned_write_capacity_auto_scaling_settings: NotRequired[
        "capo_dynamodb.types.auto_scaling_settings_description.AutoScalingSettingsDescription"
    ]
    """<p>Auto scaling settings for a global table replica's write capacity units.</p>"""
    replica_global_secondary_index_settings: NotRequired[
        "capo_dynamodb.types.replica_global_secondary_index_settings_description_list.ReplicaGlobalSecondaryIndexSettingsDescriptionList"
    ]
    """<p>Replica global secondary index settings for the global table.</p>"""
    replica_table_class_summary: NotRequired[
        "capo_dynamodb.types.table_class_summary.TableClassSummary"
    ]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ReplicaSettingsDescription:
    out: ReplicaSettingsDescription = {}  # type: ignore[typeddict-item]
    if data.get("RegionName") is not None:
        out["region_name"] = data["RegionName"]
    else:
        out["region_name"] = ""
    if data.get("ReplicaStatus") is not None:
        import capo_dynamodb.types.replica_status

        out["replica_status"] = (
            capo_dynamodb.types.replica_status._deserialize_aws_json_1_0(
                data["ReplicaStatus"]
            )
        )
    if data.get("ReplicaBillingModeSummary") is not None:
        import capo_dynamodb.types.billing_mode_summary

        out["replica_billing_mode_summary"] = (
            capo_dynamodb.types.billing_mode_summary._deserialize_aws_json_1_0(
                data["ReplicaBillingModeSummary"]
            )
        )
    if data.get("ReplicaProvisionedReadCapacityUnits") is not None:
        out["replica_provisioned_read_capacity_units"] = data[
            "ReplicaProvisionedReadCapacityUnits"
        ]
    if data.get("ReplicaProvisionedReadCapacityAutoScalingSettings") is not None:
        import capo_dynamodb.types.auto_scaling_settings_description

        out["replica_provisioned_read_capacity_auto_scaling_settings"] = (
            capo_dynamodb.types.auto_scaling_settings_description._deserialize_aws_json_1_0(
                data["ReplicaProvisionedReadCapacityAutoScalingSettings"]
            )
        )
    if data.get("ReplicaProvisionedWriteCapacityUnits") is not None:
        out["replica_provisioned_write_capacity_units"] = data[
            "ReplicaProvisionedWriteCapacityUnits"
        ]
    if data.get("ReplicaProvisionedWriteCapacityAutoScalingSettings") is not None:
        import capo_dynamodb.types.auto_scaling_settings_description

        out["replica_provisioned_write_capacity_auto_scaling_settings"] = (
            capo_dynamodb.types.auto_scaling_settings_description._deserialize_aws_json_1_0(
                data["ReplicaProvisionedWriteCapacityAutoScalingSettings"]
            )
        )
    if data.get("ReplicaGlobalSecondaryIndexSettings") is not None:
        import capo_dynamodb.types.replica_global_secondary_index_settings_description_list

        out["replica_global_secondary_index_settings"] = (
            capo_dynamodb.types.replica_global_secondary_index_settings_description_list._deserialize_aws_json_1_0(
                data["ReplicaGlobalSecondaryIndexSettings"]
            )
        )
    if data.get("ReplicaTableClassSummary") is not None:
        import capo_dynamodb.types.table_class_summary

        out["replica_table_class_summary"] = (
            capo_dynamodb.types.table_class_summary._deserialize_aws_json_1_0(
                data["ReplicaTableClassSummary"]
            )
        )
    return out
