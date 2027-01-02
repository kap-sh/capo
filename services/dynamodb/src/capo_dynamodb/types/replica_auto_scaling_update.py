"""Generated from Smithy shape ``com.amazonaws.dynamodb#ReplicaAutoScalingUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.auto_scaling_settings_update
    import capo_dynamodb.types.region_name
    import capo_dynamodb.types.replica_global_secondary_index_auto_scaling_update_list


class ReplicaAutoScalingUpdate(TypedDict, closed=True):
    region_name: "capo_dynamodb.types.region_name.RegionName"
    """<p>The Region where the replica exists.</p>"""
    replica_global_secondary_index_updates: NotRequired[
        "capo_dynamodb.types.replica_global_secondary_index_auto_scaling_update_list.ReplicaGlobalSecondaryIndexAutoScalingUpdateList"
    ]
    """<p>Represents the auto scaling settings of global secondary indexes that will be modified.</p>"""
    replica_provisioned_read_capacity_auto_scaling_update: NotRequired[
        "capo_dynamodb.types.auto_scaling_settings_update.AutoScalingSettingsUpdate"
    ]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ReplicaAutoScalingUpdate) -> dict:
    out: dict = {}
    out["RegionName"] = value["region_name"]
    if "replica_global_secondary_index_updates" in value:
        import capo_dynamodb.types.replica_global_secondary_index_auto_scaling_update_list

        out["ReplicaGlobalSecondaryIndexUpdates"] = (
            capo_dynamodb.types.replica_global_secondary_index_auto_scaling_update_list._serialize_aws_json_1_0(
                value["replica_global_secondary_index_updates"]
            )
        )
    if "replica_provisioned_read_capacity_auto_scaling_update" in value:
        import capo_dynamodb.types.auto_scaling_settings_update

        out["ReplicaProvisionedReadCapacityAutoScalingUpdate"] = (
            capo_dynamodb.types.auto_scaling_settings_update._serialize_aws_json_1_0(
                value["replica_provisioned_read_capacity_auto_scaling_update"]
            )
        )
    return out
