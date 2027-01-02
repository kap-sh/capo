"""Generated from Smithy shape ``com.amazonaws.dynamodb#ReplicaAutoScalingUpdateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.replica_auto_scaling_update

ReplicaAutoScalingUpdateList: TypeAlias = list[
    "capo_dynamodb.types.replica_auto_scaling_update.ReplicaAutoScalingUpdate"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ReplicaAutoScalingUpdateList) -> list:
    import capo_dynamodb.types.replica_auto_scaling_update

    out: list = []
    for item in value:
        out.append(
            capo_dynamodb.types.replica_auto_scaling_update._serialize_aws_json_1_0(
                item
            )
        )
    return out
