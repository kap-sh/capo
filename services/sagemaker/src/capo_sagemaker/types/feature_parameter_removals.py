"""Generated from Smithy shape ``com.amazonaws.sagemaker#FeatureParameterRemovals``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.feature_parameter_key

FeatureParameterRemovals: TypeAlias = list[
    "capo_sagemaker.types.feature_parameter_key.FeatureParameterKey"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FeatureParameterRemovals) -> list:
    return list(value)
