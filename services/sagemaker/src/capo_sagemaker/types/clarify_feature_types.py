"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClarifyFeatureTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.clarify_feature_type

ClarifyFeatureTypes: TypeAlias = list[
    "capo_sagemaker.types.clarify_feature_type.ClarifyFeatureType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClarifyFeatureTypes) -> list:
    import capo_sagemaker.types.clarify_feature_type

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.clarify_feature_type._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ClarifyFeatureTypes:
    import capo_sagemaker.types.clarify_feature_type

    out: ClarifyFeatureTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.clarify_feature_type._deserialize_aws_json_1_1(item)
        )
    return out
