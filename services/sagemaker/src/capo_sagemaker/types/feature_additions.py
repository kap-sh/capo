"""Generated from Smithy shape ``com.amazonaws.sagemaker#FeatureAdditions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.feature_definition

FeatureAdditions: TypeAlias = list[
    "capo_sagemaker.types.feature_definition.FeatureDefinition"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: FeatureAdditions) -> list:
    import capo_sagemaker.types.feature_definition

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.feature_definition.serialize_aws_json_1_1(item))
    return out
