"""Generated from Smithy shape ``com.amazonaws.ecs#StopServiceDeploymentStopType``."""

from typing import Literal, TypeAlias

StopServiceDeploymentStopType: TypeAlias = Literal[
    "ABORT",
    "ROLLBACK",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopServiceDeploymentStopType) -> str:
    return value
