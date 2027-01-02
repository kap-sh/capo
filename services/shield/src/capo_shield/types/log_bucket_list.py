"""Generated from Smithy shape ``com.amazonaws.shield#LogBucketList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_shield.types.log_bucket

LogBucketList: TypeAlias = list["capo_shield.types.log_bucket.LogBucket"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LogBucketList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> LogBucketList:
    return [item for item in data if item is not None]
