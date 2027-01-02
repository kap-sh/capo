"""Generated from Smithy shape ``com.amazonaws.dynamodb#GlobalSecondaryIndexAutoScalingUpdateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.global_secondary_index_auto_scaling_update

GlobalSecondaryIndexAutoScalingUpdateList: TypeAlias = list[
    "capo_dynamodb.types.global_secondary_index_auto_scaling_update.GlobalSecondaryIndexAutoScalingUpdate"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GlobalSecondaryIndexAutoScalingUpdateList) -> list:
    import capo_dynamodb.types.global_secondary_index_auto_scaling_update

    out: list = []
    for item in value:
        out.append(
            capo_dynamodb.types.global_secondary_index_auto_scaling_update._serialize_aws_json_1_0(
                item
            )
        )
    return out
