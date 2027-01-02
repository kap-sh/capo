"""Generated from Smithy shape ``com.amazonaws.sagemaker#ExecutionRoleSessionNameMode``."""

from typing import Literal, TypeAlias, cast

ExecutionRoleSessionNameMode: TypeAlias = Literal[
    "STATIC",
    "USER_IDENTITY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExecutionRoleSessionNameMode) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ExecutionRoleSessionNameMode:
    return cast(ExecutionRoleSessionNameMode, data)
