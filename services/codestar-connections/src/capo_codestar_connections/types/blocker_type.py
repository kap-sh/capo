"""Generated from Smithy shape ``com.amazonaws.codestarconnections#BlockerType``."""

from typing import Literal, TypeAlias, cast

BlockerType: TypeAlias = Literal["AUTOMATED",]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> BlockerType:
    return cast(BlockerType, data)
