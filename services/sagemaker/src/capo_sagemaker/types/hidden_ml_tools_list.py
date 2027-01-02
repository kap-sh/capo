"""Generated from Smithy shape ``com.amazonaws.sagemaker#HiddenMlToolsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.ml_tools

HiddenMlToolsList: TypeAlias = list["capo_sagemaker.types.ml_tools.MlTools"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HiddenMlToolsList) -> list:
    import capo_sagemaker.types.ml_tools

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.ml_tools._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> HiddenMlToolsList:
    import capo_sagemaker.types.ml_tools

    out: HiddenMlToolsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.ml_tools._deserialize_aws_json_1_1(item))
    return out
