"""Generated from Smithy shape ``com.amazonaws.ssm#OpsItemEventFilterKey``."""

from typing import Literal, TypeAlias

OpsItemEventFilterKey: TypeAlias = Literal["OpsItemId",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpsItemEventFilterKey) -> str:
    return value
