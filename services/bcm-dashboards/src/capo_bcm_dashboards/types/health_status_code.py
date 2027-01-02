"""Generated from Smithy shape ``com.amazonaws.bcmdashboards#HealthStatusCode``."""

from typing import Literal, TypeAlias, cast

HealthStatusCode: TypeAlias = Literal[
    "HEALTHY",
    "UNHEALTHY",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> HealthStatusCode:
    return cast(HealthStatusCode, data)
