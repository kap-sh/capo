"""Generated from Smithy shape ``com.amazonaws.emr#ReconfigurationType``."""

from typing import Literal, TypeAlias

ReconfigurationType: TypeAlias = Literal[
    "OVERWRITE",
    "MERGE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReconfigurationType) -> str:
    return value
