"""Generated from Smithy shape ``com.amazonaws.glue#ContentType``."""

from typing import Literal, TypeAlias

ContentType: TypeAlias = Literal[
    "APPLICATION_JSON",
    "URL_ENCODED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContentType) -> str:
    return value
