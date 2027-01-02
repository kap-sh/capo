"""Generated from Smithy shape ``com.amazonaws.forecast#FeaturizationPipeline``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_forecast.types.featurization_method

FeaturizationPipeline: TypeAlias = list[
    "capo_forecast.types.featurization_method.FeaturizationMethod"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FeaturizationPipeline) -> list:
    import capo_forecast.types.featurization_method

    out: list = []
    for item in value:
        out.append(
            capo_forecast.types.featurization_method._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> FeaturizationPipeline:
    import capo_forecast.types.featurization_method

    out: FeaturizationPipeline = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_forecast.types.featurization_method._deserialize_aws_json_1_1(item)
        )
    return out
