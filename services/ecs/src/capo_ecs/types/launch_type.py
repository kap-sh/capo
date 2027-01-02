"""Generated from Smithy shape ``com.amazonaws.ecs#LaunchType``."""

from typing import Literal, TypeAlias, cast

LaunchType: TypeAlias = Literal[
    "EC2",
    "FARGATE",
    "EXTERNAL",
    "MANAGED_INSTANCES",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: LaunchType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> LaunchType:
    return cast(LaunchType, data)
