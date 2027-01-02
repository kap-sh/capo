"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#ShardIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_keyspacesstreams.types.shard_id

ShardIdList: TypeAlias = list["capo_keyspacesstreams.types.shard_id.ShardId"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ShardIdList:
    return [item for item in data if item is not None]
