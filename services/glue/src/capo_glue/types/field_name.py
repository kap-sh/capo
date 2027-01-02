"""Generated from Smithy shape ``com.amazonaws.glue#FieldName``."""

from typing import Literal, TypeAlias

FieldName: TypeAlias = Literal[
    "CRAWL_ID",
    "STATE",
    "START_TIME",
    "END_TIME",
    "DPU_HOUR",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FieldName) -> str:
    return value
