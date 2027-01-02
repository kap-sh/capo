"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ListInsightsDataType``."""

from typing import Literal, TypeAlias

ListInsightsDataType: TypeAlias = Literal["InsightsEvents",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListInsightsDataType) -> str:
    return value
