"""Generated from Smithy shape ``com.amazonaws.codecommit#ReplacementTypeEnum``."""

from typing import Literal, TypeAlias

ReplacementTypeEnum: TypeAlias = Literal[
    "KEEP_BASE",
    "KEEP_SOURCE",
    "KEEP_DESTINATION",
    "USE_NEW_CONTENT",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReplacementTypeEnum) -> str:
    return value
