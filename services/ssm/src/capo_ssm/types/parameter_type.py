"""Generated from Smithy shape ``com.amazonaws.ssm#ParameterType``."""

from typing import Literal, TypeAlias, cast

ParameterType: TypeAlias = Literal[
    "String",
    "StringList",
    "SecureString",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ParameterType) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> ParameterType:
    return cast(ParameterType, data)
