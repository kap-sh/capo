"""Generated from Smithy shape ``com.amazonaws.kinesis#ShardIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis.types.shard_id

ShardIdList: TypeAlias = list["capo_kinesis.types.shard_id.ShardId"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ShardIdList:
    return [item for item in data if item is not None]
