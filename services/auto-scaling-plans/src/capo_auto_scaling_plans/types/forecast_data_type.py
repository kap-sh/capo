"""Generated from Smithy shape ``com.amazonaws.autoscalingplans#ForecastDataType``."""

from typing import Literal, TypeAlias

ForecastDataType: TypeAlias = Literal[
    "CapacityForecast",
    "LoadForecast",
    "ScheduledActionMinCapacity",
    "ScheduledActionMaxCapacity",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ForecastDataType) -> str:
    return value
