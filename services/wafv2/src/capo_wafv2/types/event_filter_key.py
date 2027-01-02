"""Generated from Smithy shape ``com.amazonaws.wafv2#EventFilterKey``."""

from typing import Literal, TypeAlias

EventFilterKey: TypeAlias = Literal[
    "EVENT_CATEGORY",
    "RESOURCE_ARN",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventFilterKey) -> str:
    return value
