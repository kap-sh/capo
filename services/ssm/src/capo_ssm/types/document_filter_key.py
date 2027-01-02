"""Generated from Smithy shape ``com.amazonaws.ssm#DocumentFilterKey``."""

from typing import Literal, TypeAlias

DocumentFilterKey: TypeAlias = Literal[
    "Name",
    "Owner",
    "PlatformTypes",
    "DocumentType",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DocumentFilterKey) -> str:
    return value
