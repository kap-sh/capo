"""Generated from Smithy shape ``com.amazonaws.glue#ResourceShareType``."""

from typing import Literal, TypeAlias

ResourceShareType: TypeAlias = Literal[
    "FOREIGN",
    "ALL",
    "FEDERATED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceShareType) -> str:
    return value
