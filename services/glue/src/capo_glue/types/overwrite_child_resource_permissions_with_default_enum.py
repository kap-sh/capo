"""Generated from Smithy shape ``com.amazonaws.glue#OverwriteChildResourcePermissionsWithDefaultEnum``."""

from typing import Literal, TypeAlias

OverwriteChildResourcePermissionsWithDefaultEnum: TypeAlias = Literal[
    "Accept",
    "Deny",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: OverwriteChildResourcePermissionsWithDefaultEnum,
) -> str:
    return value
