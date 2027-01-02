"""Generated from Smithy shape ``com.amazonaws.b2bi#ConversionSourceFormat``."""

from typing import Literal, TypeAlias

ConversionSourceFormat: TypeAlias = Literal[
    "JSON",
    "XML",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ConversionSourceFormat) -> str:
    return value
