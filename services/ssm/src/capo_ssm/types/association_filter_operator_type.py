"""Generated from Smithy shape ``com.amazonaws.ssm#AssociationFilterOperatorType``."""

from typing import Literal, TypeAlias

AssociationFilterOperatorType: TypeAlias = Literal[
    "EQUAL",
    "LESS_THAN",
    "GREATER_THAN",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssociationFilterOperatorType) -> str:
    return value
