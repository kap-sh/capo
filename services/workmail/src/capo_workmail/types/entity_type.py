"""Generated from Smithy shape ``com.amazonaws.workmail#EntityType``."""

from typing import Literal, TypeAlias, cast

EntityType: TypeAlias = Literal[
    "GROUP",
    "USER",
    "RESOURCE",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> EntityType:
    return cast(EntityType, data)
