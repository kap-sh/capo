"""Generated from Smithy shape ``com.amazonaws.ssm#OpsItemEventFilterOperator``."""

from typing import Literal, TypeAlias

OpsItemEventFilterOperator: TypeAlias = Literal["Equal",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpsItemEventFilterOperator) -> str:
    return value
