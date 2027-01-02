"""Generated from Smithy shape ``com.amazonaws.kms#ImportType``."""

from typing import Literal, TypeAlias

ImportType: TypeAlias = Literal[
    "NEW_KEY_MATERIAL",
    "EXISTING_KEY_MATERIAL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImportType) -> str:
    return value
