"""Generated from Smithy shape ``com.amazonaws.codestarconnections#BlockerStatus``."""

from typing import Literal, TypeAlias, cast

BlockerStatus: TypeAlias = Literal[
    "ACTIVE",
    "RESOLVED",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> BlockerStatus:
    return cast(BlockerStatus, data)
