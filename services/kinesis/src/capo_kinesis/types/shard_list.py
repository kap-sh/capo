"""Generated from Smithy shape ``com.amazonaws.kinesis#ShardList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis.types.shard

ShardList: TypeAlias = list["capo_kinesis.types.shard.Shard"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ShardList:
    import capo_kinesis.types.shard

    out: ShardList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kinesis.types.shard._deserialize_aws_json_1_1(item))
    return out
