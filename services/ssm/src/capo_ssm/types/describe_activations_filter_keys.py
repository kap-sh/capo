"""Generated from Smithy shape ``com.amazonaws.ssm#DescribeActivationsFilterKeys``."""

from typing import Literal, TypeAlias

DescribeActivationsFilterKeys: TypeAlias = Literal[
    "ActivationIds",
    "DefaultInstanceName",
    "IamRole",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeActivationsFilterKeys) -> str:
    return value
