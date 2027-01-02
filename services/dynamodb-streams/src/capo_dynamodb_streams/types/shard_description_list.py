"""Generated from Smithy shape ``com.amazonaws.dynamodbstreams#ShardDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb_streams.types.shard

ShardDescriptionList: TypeAlias = list["capo_dynamodb_streams.types.shard.Shard"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ShardDescriptionList:
    import capo_dynamodb_streams.types.shard

    out: ShardDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dynamodb_streams.types.shard._deserialize_aws_json_1_0(item))
    return out
