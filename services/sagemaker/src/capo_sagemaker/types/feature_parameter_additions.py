"""Generated from Smithy shape ``com.amazonaws.sagemaker#FeatureParameterAdditions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.feature_parameter

FeatureParameterAdditions: TypeAlias = list[
    "capo_sagemaker.types.feature_parameter.FeatureParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FeatureParameterAdditions) -> list:
    import capo_sagemaker.types.feature_parameter

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.feature_parameter._serialize_aws_json_1_1(item))
    return out
