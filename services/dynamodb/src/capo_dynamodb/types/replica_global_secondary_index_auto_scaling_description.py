"""Generated from Smithy shape ``com.amazonaws.dynamodb#ReplicaGlobalSecondaryIndexAutoScalingDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.auto_scaling_settings_description
    import capo_dynamodb.types.index_name
    import capo_dynamodb.types.index_status


class ReplicaGlobalSecondaryIndexAutoScalingDescription(TypedDict, closed=True):
    index_name: NotRequired["capo_dynamodb.types.index_name.IndexName"]
    """<p>The name of the global secondary index.</p>"""
    index_status: NotRequired["capo_dynamodb.types.index_status.IndexStatus"]
    """<p>The current state of the replica global secondary index:</p> <ul> <li> <p> <code>CREATING</code> - The index is being created.</p> </li> <li> <p> <code>UPDATING</code> - The table/index configuration is being updated. The table/index remains available for data operations when <code>UPDATING</code> </p> </li> <li> <p> <code>DELETING</code> - The index is being deleted.</p> </li> <li> <p> <code>ACTIVE</code> - The index is ready for use.</p> </li> </ul>"""
    provisioned_read_capacity_auto_scaling_settings: NotRequired[
        "capo_dynamodb.types.auto_scaling_settings_description.AutoScalingSettingsDescription"
    ]
    provisioned_write_capacity_auto_scaling_settings: NotRequired[
        "capo_dynamodb.types.auto_scaling_settings_description.AutoScalingSettingsDescription"
    ]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> ReplicaGlobalSecondaryIndexAutoScalingDescription:
    out: ReplicaGlobalSecondaryIndexAutoScalingDescription = {}  # type: ignore[typeddict-item]
    if data.get("IndexName") is not None:
        out["index_name"] = data["IndexName"]
    if data.get("IndexStatus") is not None:
        import capo_dynamodb.types.index_status

        out["index_status"] = (
            capo_dynamodb.types.index_status._deserialize_aws_json_1_0(
                data["IndexStatus"]
            )
        )
    if data.get("ProvisionedReadCapacityAutoScalingSettings") is not None:
        import capo_dynamodb.types.auto_scaling_settings_description

        out["provisioned_read_capacity_auto_scaling_settings"] = (
            capo_dynamodb.types.auto_scaling_settings_description._deserialize_aws_json_1_0(
                data["ProvisionedReadCapacityAutoScalingSettings"]
            )
        )
    if data.get("ProvisionedWriteCapacityAutoScalingSettings") is not None:
        import capo_dynamodb.types.auto_scaling_settings_description

        out["provisioned_write_capacity_auto_scaling_settings"] = (
            capo_dynamodb.types.auto_scaling_settings_description._deserialize_aws_json_1_0(
                data["ProvisionedWriteCapacityAutoScalingSettings"]
            )
        )
    return out
