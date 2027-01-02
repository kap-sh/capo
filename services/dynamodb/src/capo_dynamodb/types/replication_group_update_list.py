"""Generated from Smithy shape ``com.amazonaws.dynamodb#ReplicationGroupUpdateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.replication_group_update

ReplicationGroupUpdateList: TypeAlias = list[
    "capo_dynamodb.types.replication_group_update.ReplicationGroupUpdate"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ReplicationGroupUpdateList) -> list:
    import capo_dynamodb.types.replication_group_update

    out: list = []
    for item in value:
        out.append(
            capo_dynamodb.types.replication_group_update._serialize_aws_json_1_0(item)
        )
    return out
