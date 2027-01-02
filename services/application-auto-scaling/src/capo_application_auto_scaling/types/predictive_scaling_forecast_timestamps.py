"""Generated from Smithy shape ``com.amazonaws.applicationautoscaling#PredictiveScalingForecastTimestamps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_auto_scaling.types.timestamp_type

PredictiveScalingForecastTimestamps: TypeAlias = list[
    "capo_application_auto_scaling.types.timestamp_type.TimestampType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PredictiveScalingForecastTimestamps:
    import capo_application_auto_scaling.types.timestamp_type

    out: PredictiveScalingForecastTimestamps = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_auto_scaling.types.timestamp_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
