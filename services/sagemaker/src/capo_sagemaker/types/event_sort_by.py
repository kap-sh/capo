"""Generated from Smithy shape ``com.amazonaws.sagemaker#EventSortBy``."""

from typing import Literal, TypeAlias

EventSortBy: TypeAlias = Literal["EventTime",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventSortBy) -> str:
    return value
