"""Generated from Smithy shape ``com.amazonaws.sagemaker#HiddenAppTypesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.app_type

HiddenAppTypesList: TypeAlias = list["capo_sagemaker.types.app_type.AppType"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HiddenAppTypesList) -> list:
    import capo_sagemaker.types.app_type

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.app_type._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> HiddenAppTypesList:
    import capo_sagemaker.types.app_type

    out: HiddenAppTypesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.app_type._deserialize_aws_json_1_1(item))
    return out
