"""Generated from Smithy shape ``com.amazonaws.glue#TransformSortColumnType``."""

from typing import Literal, TypeAlias

TransformSortColumnType: TypeAlias = Literal[
    "NAME",
    "TRANSFORM_TYPE",
    "STATUS",
    "CREATED",
    "LAST_MODIFIED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TransformSortColumnType) -> str:
    return value
