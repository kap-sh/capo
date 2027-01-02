"""Generated from Smithy shape ``com.amazonaws.wafv2#TimeSeriesStatisticType``."""

from typing import Literal, TypeAlias

TimeSeriesStatisticType: TypeAlias = Literal[
    "DATE_HISTOGRAM",
    "PAYMENT_TRAFFIC",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TimeSeriesStatisticType) -> str:
    return value
