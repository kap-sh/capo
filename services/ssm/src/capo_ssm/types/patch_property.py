"""Generated from Smithy shape ``com.amazonaws.ssm#PatchProperty``."""

from typing import Literal, TypeAlias

PatchProperty: TypeAlias = Literal[
    "PRODUCT",
    "PRODUCT_FAMILY",
    "CLASSIFICATION",
    "MSRC_SEVERITY",
    "PRIORITY",
    "SEVERITY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PatchProperty) -> str:
    return value
