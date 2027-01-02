"""Generated from Smithy shape ``com.amazonaws.ecs#HealthStatus``."""

from typing import Literal, TypeAlias, cast

HealthStatus: TypeAlias = Literal[
    "HEALTHY",
    "UNHEALTHY",
    "UNKNOWN",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> HealthStatus:
    return cast(HealthStatus, data)
