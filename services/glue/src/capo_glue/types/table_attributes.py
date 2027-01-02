"""Generated from Smithy shape ``com.amazonaws.glue#TableAttributes``."""

from typing import Literal, TypeAlias

TableAttributes: TypeAlias = Literal[
    "NAME",
    "TABLE_TYPE",
    "DEFAULT",
    "LATEST_ICEBERG_METADATA",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TableAttributes) -> str:
    return value
