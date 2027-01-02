"""Generated from Smithy shape ``com.amazonaws.glue#Language``."""

from typing import Literal, TypeAlias

Language: TypeAlias = Literal[
    "PYTHON",
    "SCALA",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Language) -> str:
    return value
