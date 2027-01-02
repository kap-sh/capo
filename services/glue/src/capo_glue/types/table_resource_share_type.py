"""Generated from Smithy shape ``com.amazonaws.glue#TableResourceShareType``."""

from typing import Literal, TypeAlias

TableResourceShareType: TypeAlias = Literal[
    "FEDERATED",
    "ALL",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TableResourceShareType) -> str:
    return value
