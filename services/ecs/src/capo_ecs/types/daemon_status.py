"""Generated from Smithy shape ``com.amazonaws.ecs#DaemonStatus``."""

from typing import Literal, TypeAlias, cast

DaemonStatus: TypeAlias = Literal[
    "ACTIVE",
    "DELETE_IN_PROGRESS",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> DaemonStatus:
    return cast(DaemonStatus, data)
