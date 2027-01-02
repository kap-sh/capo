"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#ShardFilterType``."""

from typing import Literal, TypeAlias

ShardFilterType: TypeAlias = Literal["CHILD_SHARDS",]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ShardFilterType) -> str:
    return value
