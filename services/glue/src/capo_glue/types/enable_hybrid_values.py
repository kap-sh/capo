"""Generated from Smithy shape ``com.amazonaws.glue#EnableHybridValues``."""

from typing import Literal, TypeAlias

EnableHybridValues: TypeAlias = Literal[
    "TRUE",
    "FALSE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EnableHybridValues) -> str:
    return value
