"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelLatencyThresholds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.model_latency_threshold

ModelLatencyThresholds: TypeAlias = list[
    "capo_sagemaker.types.model_latency_threshold.ModelLatencyThreshold"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelLatencyThresholds) -> list:
    import capo_sagemaker.types.model_latency_threshold

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.model_latency_threshold._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ModelLatencyThresholds:
    import capo_sagemaker.types.model_latency_threshold

    out: ModelLatencyThresholds = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.model_latency_threshold._deserialize_aws_json_1_1(item)
        )
    return out
