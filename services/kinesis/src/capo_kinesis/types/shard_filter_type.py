"""Generated from Smithy shape ``com.amazonaws.kinesis#ShardFilterType``."""

from typing import Literal, TypeAlias

ShardFilterType: TypeAlias = Literal[
    "AFTER_SHARD_ID",
    "AT_TRIM_HORIZON",
    "FROM_TRIM_HORIZON",
    "AT_LATEST",
    "AT_TIMESTAMP",
    "FROM_TIMESTAMP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ShardFilterType) -> str:
    return value
