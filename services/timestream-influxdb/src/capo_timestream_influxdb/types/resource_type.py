"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#ResourceType``."""

from typing import Literal, TypeAlias, cast

ResourceType: TypeAlias = Literal[
    "DB_INSTANCE",
    "DB_CLUSTER",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> ResourceType:
    return cast(ResourceType, data)
