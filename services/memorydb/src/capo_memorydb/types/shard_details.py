"""Generated from Smithy shape ``com.amazonaws.memorydb#ShardDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.shard_detail

ShardDetails: TypeAlias = list["capo_memorydb.types.shard_detail.ShardDetail"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ShardDetails:
    import capo_memorydb.types.shard_detail

    out: ShardDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.shard_detail._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ShardDetails:
    import capo_memorydb.types.shard_detail

    out: ShardDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.shard_detail._deserialize_cbor(item))
    return out
