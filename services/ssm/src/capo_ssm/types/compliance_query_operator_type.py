"""Generated from Smithy shape ``com.amazonaws.ssm#ComplianceQueryOperatorType``."""

from typing import Literal, TypeAlias

ComplianceQueryOperatorType: TypeAlias = Literal[
    "EQUAL",
    "NOT_EQUAL",
    "BEGIN_WITH",
    "LESS_THAN",
    "GREATER_THAN",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ComplianceQueryOperatorType) -> str:
    return value
