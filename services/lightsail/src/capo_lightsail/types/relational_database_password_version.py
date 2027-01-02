"""Generated from Smithy shape ``com.amazonaws.lightsail#RelationalDatabasePasswordVersion``."""

from typing import Literal, TypeAlias

RelationalDatabasePasswordVersion: TypeAlias = Literal[
    "CURRENT",
    "PREVIOUS",
    "PENDING",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RelationalDatabasePasswordVersion) -> str:
    return value
