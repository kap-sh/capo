"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#Tenancy``."""

from typing import Literal, TypeAlias

Tenancy: TypeAlias = Literal[
    "DEDICATED",
    "SHARED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Tenancy) -> str:
    return value
