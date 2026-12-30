"""Generated from Smithy shape ``com.amazonaws.bcmrecommendedactions#FilterName``."""

from typing import Literal, TypeAlias

FilterName: TypeAlias = Literal[
    "FEATURE",
    "SEVERITY",
    "TYPE",
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: FilterName) -> str:
    return value
