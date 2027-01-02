"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#AnomalyDetectors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.anomaly_detector

AnomalyDetectors: TypeAlias = list[
    "capo_cloudwatch_logs.types.anomaly_detector.AnomalyDetector"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AnomalyDetectors:
    import capo_cloudwatch_logs.types.anomaly_detector

    out: AnomalyDetectors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.anomaly_detector._deserialize_aws_json_1_1(item)
        )
    return out
