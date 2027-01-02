"""Generated from Smithy shape ``com.amazonaws.b2bi#MappingType``."""

from typing import Literal, TypeAlias

MappingType: TypeAlias = Literal[
    "JSONATA",
    "XSLT",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MappingType) -> str:
    return value
