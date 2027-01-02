"""Generated from Smithy shape ``com.amazonaws.wafv2#GroupByType``."""

from typing import Literal, TypeAlias

GroupByType: TypeAlias = Literal[
    "NAME",
    "CATEGORY",
    "INTENT",
    "ORGANIZATION",
    "WEBACL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GroupByType) -> str:
    return value
