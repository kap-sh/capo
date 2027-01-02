"""Generated from Smithy shape ``com.amazonaws.wafv2#EventIncludeField``."""

from typing import Literal, TypeAlias

EventIncludeField: TypeAlias = Literal["TIMELINE",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventIncludeField) -> str:
    return value
