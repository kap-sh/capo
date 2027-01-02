"""Generated from Smithy shape ``com.amazonaws.dynamodbstreams#ShardIteratorType``."""

from typing import Literal, TypeAlias

ShardIteratorType: TypeAlias = Literal[
    "TRIM_HORIZON",
    "LATEST",
    "AT_SEQUENCE_NUMBER",
    "AFTER_SEQUENCE_NUMBER",
    "AT_TIMESTAMP",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ShardIteratorType) -> str:
    return value
