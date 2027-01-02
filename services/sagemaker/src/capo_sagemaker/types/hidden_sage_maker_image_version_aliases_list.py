"""Generated from Smithy shape ``com.amazonaws.sagemaker#HiddenSageMakerImageVersionAliasesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.hidden_sage_maker_image

HiddenSageMakerImageVersionAliasesList: TypeAlias = list[
    "capo_sagemaker.types.hidden_sage_maker_image.HiddenSageMakerImage"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HiddenSageMakerImageVersionAliasesList) -> list:
    import capo_sagemaker.types.hidden_sage_maker_image

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.hidden_sage_maker_image._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> HiddenSageMakerImageVersionAliasesList:
    import capo_sagemaker.types.hidden_sage_maker_image

    out: HiddenSageMakerImageVersionAliasesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.hidden_sage_maker_image._deserialize_aws_json_1_1(item)
        )
    return out
