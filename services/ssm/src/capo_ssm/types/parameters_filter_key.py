"""Generated from Smithy shape ``com.amazonaws.ssm#ParametersFilterKey``."""

from typing import Literal, TypeAlias

ParametersFilterKey: TypeAlias = Literal[
    "Name",
    "Type",
    "KeyId",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ParametersFilterKey) -> str:
    return value
