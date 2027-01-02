"""Generated from Smithy shape ``com.amazonaws.autoscalingplans#PredictiveScalingMode``."""

from typing import Literal, TypeAlias, cast

PredictiveScalingMode: TypeAlias = Literal[
    "ForecastAndScale",
    "ForecastOnly",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PredictiveScalingMode) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> PredictiveScalingMode:
    return cast(PredictiveScalingMode, data)
