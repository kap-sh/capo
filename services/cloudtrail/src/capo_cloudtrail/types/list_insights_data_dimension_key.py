"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ListInsightsDataDimensionKey``."""

from typing import Literal, TypeAlias

ListInsightsDataDimensionKey: TypeAlias = Literal[
    "EventId",
    "EventName",
    "EventSource",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListInsightsDataDimensionKey) -> str:
    return value
