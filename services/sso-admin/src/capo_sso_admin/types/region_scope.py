"""Generated from Smithy shape ``com.amazonaws.ssoadmin#RegionScope``."""

from typing import Literal, TypeAlias

RegionScope: TypeAlias = Literal[
    "CURRENT_REGION",
    "ALL_REGIONS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RegionScope) -> str:
    return value
