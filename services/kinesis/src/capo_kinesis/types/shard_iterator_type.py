"""Generated from Smithy shape ``com.amazonaws.kinesis#ShardIteratorType``."""

from typing import Literal, TypeAlias

ShardIteratorType: TypeAlias = Literal[
    "AT_SEQUENCE_NUMBER",
    "AFTER_SEQUENCE_NUMBER",
    "TRIM_HORIZON",
    "LATEST",
    "AT_TIMESTAMP",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ShardIteratorType) -> str:
    return value
