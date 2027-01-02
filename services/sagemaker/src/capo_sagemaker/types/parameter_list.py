"""Generated from Smithy shape ``com.amazonaws.sagemaker#ParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.parameter

ParameterList: TypeAlias = list["capo_sagemaker.types.parameter.Parameter"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ParameterList) -> list:
    import capo_sagemaker.types.parameter

    out: list = []
    for item in value:
        out.append(capo_sagemaker.types.parameter._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ParameterList:
    import capo_sagemaker.types.parameter

    out: ParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.parameter._deserialize_aws_json_1_1(item))
    return out
