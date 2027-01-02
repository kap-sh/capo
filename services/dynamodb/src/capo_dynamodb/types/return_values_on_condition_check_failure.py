"""Generated from Smithy shape ``com.amazonaws.dynamodb#ReturnValuesOnConditionCheckFailure``."""

from typing import Literal, TypeAlias

ReturnValuesOnConditionCheckFailure: TypeAlias = Literal[
    "ALL_OLD",
    "NONE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ReturnValuesOnConditionCheckFailure) -> str:
    return value
