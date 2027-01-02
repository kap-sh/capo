"""Generated from Smithy shape ``com.amazonaws.cloud9#ManagedCredentialsAction``."""

from typing import Literal, TypeAlias

ManagedCredentialsAction: TypeAlias = Literal[
    "ENABLE",
    "DISABLE",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ManagedCredentialsAction) -> str:
    return value
