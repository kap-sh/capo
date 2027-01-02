"""Generated from Smithy shape ``com.amazonaws.glue#DataQualityEngine``."""

from typing import Literal, TypeAlias

DataQualityEngine: TypeAlias = Literal[
    "SPARK",
    "PYTHON",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataQualityEngine) -> str:
    return value
