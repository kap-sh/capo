"""Generated from Smithy shape ``com.amazonaws.glue#GlueResourceType``."""

from typing import Literal, TypeAlias

GlueResourceType: TypeAlias = Literal[
    "JOB",
    "SESSION",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GlueResourceType) -> str:
    return value
