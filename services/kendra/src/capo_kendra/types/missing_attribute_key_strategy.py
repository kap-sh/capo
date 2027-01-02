"""Generated from Smithy shape ``com.amazonaws.kendra#MissingAttributeKeyStrategy``."""

from typing import Literal, TypeAlias

MissingAttributeKeyStrategy: TypeAlias = Literal[
    "IGNORE",
    "COLLAPSE",
    "EXPAND",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MissingAttributeKeyStrategy) -> str:
    return value
