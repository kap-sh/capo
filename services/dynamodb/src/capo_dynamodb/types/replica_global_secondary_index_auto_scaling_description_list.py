"""Generated from Smithy shape ``com.amazonaws.dynamodb#ReplicaGlobalSecondaryIndexAutoScalingDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.replica_global_secondary_index_auto_scaling_description

ReplicaGlobalSecondaryIndexAutoScalingDescriptionList: TypeAlias = list[
    "capo_dynamodb.types.replica_global_secondary_index_auto_scaling_description.ReplicaGlobalSecondaryIndexAutoScalingDescription"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: list,
) -> ReplicaGlobalSecondaryIndexAutoScalingDescriptionList:
    import capo_dynamodb.types.replica_global_secondary_index_auto_scaling_description

    out: ReplicaGlobalSecondaryIndexAutoScalingDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dynamodb.types.replica_global_secondary_index_auto_scaling_description._deserialize_aws_json_1_0(
                item
            )
        )
    return out
