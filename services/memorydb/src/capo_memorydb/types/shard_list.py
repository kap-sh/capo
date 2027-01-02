"""Generated from Smithy shape ``com.amazonaws.memorydb#ShardList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.shard

ShardList: TypeAlias = list["capo_memorydb.types.shard.Shard"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ShardList:
    import capo_memorydb.types.shard

    out: ShardList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.shard._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ShardList:
    import capo_memorydb.types.shard

    out: ShardList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.shard._deserialize_cbor(item))
    return out
