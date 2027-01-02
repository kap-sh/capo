"""Generated from Smithy shape ``com.amazonaws.cloudtrail#InsightsMetricDataType``."""

from typing import Literal, TypeAlias

InsightsMetricDataType: TypeAlias = Literal[
    "FillWithZeros",
    "NonZeroData",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InsightsMetricDataType) -> str:
    return value
