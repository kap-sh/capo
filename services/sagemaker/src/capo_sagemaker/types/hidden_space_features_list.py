"""Generated from Smithy shape ``com.amazonaws.sagemaker#HiddenSpaceFeaturesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.space_feature

HiddenSpaceFeaturesList: TypeAlias = list[
    "capo_sagemaker.types.space_feature.SpaceFeature"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: HiddenSpaceFeaturesList) -> list:
    import capo_sagemaker.types.space_feature

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.space_feature.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> HiddenSpaceFeaturesList:
    import capo_sagemaker.types.space_feature

    out: HiddenSpaceFeaturesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.space_feature.deserialize_aws_json_1_1(item))
    return out
