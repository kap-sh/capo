"""Generated from Smithy shape ``com.amazonaws.sagemaker#FeatureParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.feature_parameter

FeatureParameters: TypeAlias = list[
    "capo_sagemaker.types.feature_parameter.FeatureParameter"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FeatureParameters:
    import capo_sagemaker.types.feature_parameter

    out: FeatureParameters = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.feature_parameter._deserialize_aws_json_1_1(item)
        )
    return out
