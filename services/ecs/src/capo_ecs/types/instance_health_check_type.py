"""Generated from Smithy shape ``com.amazonaws.ecs#InstanceHealthCheckType``."""

from typing import Literal, TypeAlias, cast

InstanceHealthCheckType: TypeAlias = Literal[
    "CONTAINER_RUNTIME",
    "ACCELERATED_COMPUTE",
    "DAEMON",
    "AGENT_CONNECTIVITY",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> InstanceHealthCheckType:
    return cast(InstanceHealthCheckType, data)
